from django.shortcuts import render, redirect

from django.http import StreamingHttpResponse, JsonResponse, HttpResponseRedirect, HttpResponse
from django.core.exceptions import ValidationError
from django.contrib import messages
from django.views import View

import ast

from django.contrib.auth.decorators import login_required, user_passes_test, permission_required

from PIL import Image

import requests
import urllib.request
from io import BytesIO
import base64

from pyzbar.pyzbar import decode
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.core.files import File

from .forms import BookForm
from library.models import Book, Author, Publisher, Category
# Create your views here.

@login_required
@user_passes_test(lambda u: u.is_superuser)
def video_feed(request):

	return HttpResponse("Not available yet!")


@login_required
@permission_required("library.add_book", raise_exception=True)
def add_book(request):

	if request.method == 'POST':

		if "text" in request.POST:
			text = request.POST["text"]
			request.session["result"] = text

			return redirect("bookscraper:confirm")

		if "image" in request.FILES:
			image = request.FILES["image"]
			image = Image.open(image)
			decoded_list = decode(image)

			try:
				request.session["result"] = decoded_list[0].data.decode("utf-8")
			except IndexError:
				return render(request, "bookscraper/detect.html", {"errors": "No barcode detected! Try again."})

			return redirect("bookscraper:confirm")

	return render(request, "bookscraper/detect.html")

class ConfirmView(View):
	def post(self, request):
		form = BookForm(request.POST)

		title = request.POST.get('title')
		authors = request.POST.get('author_name')
		authors = ast.literal_eval(authors)
		authors = [author.strip() for author in authors]

		publisher_name = request.POST.get('publisher_name')
		category_name = request.POST.get('category_name')
		category_name = ast.literal_eval(category_name)

		published_date = request.POST.get('published_date')
		isbn=request.POST.get('isbn')
		thumbnail=request.POST.get('thumbnail')
		description=request.POST.get('description')

		publisher, _ = Publisher.objects.get_or_create(name=publisher_name)

		for category_name in category_name:
			category, _ = Category.objects.get_or_create(name=category_name)

		if thumbnail:
			response = urllib.request.urlopen(thumbnail)
			thumbnail = File(BytesIO(response.read()))

		if form.is_valid():
			book, created = Book.objects.get_or_create(
				title=title, 
				publisher=publisher, 
				published_date=published_date,
				isbn=isbn,
				description=description,
				category=category
			)
			
			if not created:
				messages.warning(request, 'Book already exists!')
				return redirect("library:book_detail", book.id)

			book.thumbnail.save(f"{book.title}.jpg", thumbnail)

			for author_name in authors:
				author, _ = Author.objects.get_or_create(name=author_name)
				book.authors.add(author)

			book.save()

			messages.success(request, 'Book added successfully!')

			return redirect("library:books")
		else:
			return render(request, "bookscraper/confirm.html", {
				"form": form,
				"errors": "Invalid form!"
			})

	def get(self, request):
		fields = "items(volumeInfo(title,authors,publisher,publishedDate,description,industryIdentifiers,categories,imageLinks(thumbnail)))"

		if "result" in request.session:
			result = request.session["result"]
			del request.session["result"]

			form = BookForm()

			params = {
				"q": result,
				"maxResults": 1,
				"fields": fields,
			}		

			response = requests.get("https://www.googleapis.com/books/v1/volumes", params=params)
			response = response.json()
			try: 
				book = response["items"][0]["volumeInfo"]
				try:
					isbn = book.get("industryIdentifiers")[0]
				except TypeError:
					isbn = {"type": "ISBN_13", "identifier": ""}
					messages.warning(request, 'No ISBN found!')
			except KeyError:
				messages.error(request, 'No book found! Try again')
				return redirect("bookscraper:add_book")

			try:
				if isbn["type"] == "ISBN_13":
					isbn = isbn["identifier"]
				else:
					isbn = book.get("industryIdentifiers")[1]["identifier"]
			except IndexError:
				isbn = ""

			try:
				authors = book["authors"]
			except KeyError:
				messages.warning(request, 'No authors found!')
				authors = []

			try:
				publisher = book["publisher"]
			except KeyError:
				messages.warning(request, 'No publisher found!')
				publisher = ""

			try:
				published_date = book["publishedDate"]
			except KeyError:
				messages.warning(request, 'No published date found!')
				published_date = ""

			try:
				description = book["description"]
			except KeyError:
				messages.warning(request, 'No description found!')
				description = ""

			try:
				thumbnail = book["imageLinks"]["thumbnail"]
			except KeyError:
				messages.warning(request, 'No thumbnail found!')
				thumbnail = ""

			try:
				categories = book["categories"]
			except KeyError:
				messages.warning(request, 'No categories found!')
				categories = []

			try:
				title = book["title"]
			except KeyError:
				messages.warning(request, 'No title found!')
				title = ""


			form.fields["title"].initial = title
			form.fields["isbn"].initial = isbn
			form.fields["publisher_name"].initial = publisher
			form.fields["published_date"].initial = published_date
			form.fields["description"].initial = description
			form.fields["thumbnail"].initial = thumbnail
			form.fields["category_name"].initial = categories
			form.fields["author_name"].initial = authors
		
			return render(request, "bookscraper/confirm.html", {"form": form})

		else:
			return redirect("bookscraper:add_book")

