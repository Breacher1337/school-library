from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, FormView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from django.contrib import messages

import datetime

from .forms import BookForm, AuthorForm, PublisherForm, CategoryForm
from .models import Book, Author, Publisher, Category, Loan, Reservation
from django.contrib.auth.mixins import UserPassesTestMixin

# Create your views here.

list_suffix = '/list'
detail_suffix = '/detail'
create_suffix = '/create'
update_suffix = '/update'
delete_suffix = '/delete'
confirm_delete_suffix = '/confirm_delete'

def index(request):
	return redirect('library:books')

class SearchBooksListView(ListView):
	model = Book
	template_name = 'library/search_results.html'
	context_object_name = 'all_books'
	
	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context['categories'] = Category.objects.all()
		return context
	
	def get_queryset(self):
		query = self.request.GET.get('q')
		category = self.request.GET.get('category')
		published_date = self.request.GET.get('published_date')
		status = self.request.GET.get('status')

		queryset = super().get_queryset()
		
		if query:
			queryset = queryset.filter(
				Q(title__icontains=query) |
				Q(authors__name__icontains=query) |
				Q(description__icontains=query)
			)

		if category:
			queryset = queryset.filter(category_id=category)

		if status:
			queryset = queryset.filter(is_available=status)

		if published_date:
			if '-' in published_date:
				start_year, end_year = published_date.split('-')
				queryset = queryset.filter(published_date__gte=start_year+"-01-01", published_date__lte=end_year+"-12-31")
			else:
				queryset = queryset.filter(published_date__icontains=published_date)

		return queryset

	
class BookListView(ListView):
	model = Book
	template_name_suffix = list_suffix
	context_object_name = 'all_books'
	ordering = ['title']

	def get_queryset(self):
		return Book.objects.all()
	
	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context['categories'] = Category.objects.all() 
		
		return context

from django import forms
	
class ReservationForm(forms.Form):
	name = forms.CharField(label='Your Name')

	def __init__(self, *args, **kwargs):
		user = kwargs.pop('user', None)
		super(ReservationForm, self).__init__(*args, **kwargs)
		
		if user:
			self.fields['name'].initial = user.get_full_name()
			self.fields['email'].initial = user.email
			# self.fields['name'].widget.attrs['disabled'] = True
			# self.fields['email'].widget.attrs['disabled'] = True
		
	email = forms.EmailField(label='Your Email')
	date = forms.DateField(label='Reservation Date', widget=forms.DateInput(attrs={'type': 'date'}))
	
class BookDetailView(DetailView):
	model = Book
	template_name = 'library/book/detail.html'
	context_object_name = 'book'
	ordering = ['title']

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		book = self.get_object()
		context['loans'] = Loan.objects.filter(book=book)
		
		if self.request.user.is_authenticated:
			context['reservation_form'] = ReservationForm(user=self.request.user)
		else:
			context['reservation_form'] = ReservationForm()

		return context
	
	def post(self, request, *args, **kwargs):
		book = self.get_object()
		reservation_form = ReservationForm(request.POST)

		if reservation_form.is_valid():
			reservation = Reservation()
			reservation.book = book
			reservation.user = request.user
			reservation.date_reserved = reservation_form.cleaned_data['date']
			reservation.save()
			messages.success(request, 'You have successfully reserved this book.')
		else:
			messages.error(request, 'There was an error with your reservation. Please try again.')
		
		return redirect('library:book_detail', pk=book.pk )
	





class BookCreate(CreateView):
	model = Book
	template_name_suffix = create_suffix
	form_class = BookForm

class BookUpdate(UpdateView):
	model = Book
	fields = ['title', 'author', 'summary', 'isbn', 'genre', 'language']

class BookDelete(DeleteView):
	model = Book
	success_url = reverse_lazy('books')
	
class PublisherListView(ListView):
	model = Publisher
	template_name_suffix = list_suffix
	context_object_name = 'all_publishers'
	ordering = ['name']

	def get_queryset(self):
		return Publisher.objects.all()
	
class PublisherDetailView(DetailView):
	model = Publisher
	template_name = 'library/publisher/detail.html'
	context_object_name = 'publisher'
	ordering = ['name']
	

class PublisherCreate(CreateView):
	model = Publisher
	template_name_suffix = create_suffix
	fields = '__all__'

class PublisherUpdate(UpdateView):
	model = Publisher
	fields = ['name', 'address', 'city', 'state_province', 'country', 'website']


class AuthorListView(ListView):
	model = Author
	template_name_suffix = list_suffix
	context_object_name = 'all_authors'
	ordering = ['last_name']

	def get_queryset(self):
		return Author.objects.all()
class AuthorDetailView(DetailView):
	model = Author
	template_name = 'library/author/detail.html'
	context_object_name = 'author'
	ordering = ['last_name']



class CategoryListView(ListView):
	model = Category
	template_name_suffix = list_suffix
	context_object_name = 'all_categories'
	ordering = ['name']

	def get_queryset(self):
		return Category.objects.all()
	
class CategoryDetailView(DetailView):
	model = Category
	template_name = 'library/category/detail.html'
	context_object_name = 'category'
	ordering = ['name']




class LoanedBooksByUserListView(ListView):
	model = Loan
	template_name_suffix = '/book_list_loaned_user'
	context_object_name = 'loaned_books'
	ordering = ['date_due']

	def get_queryset(self):
		return Loan.objects.filter(loaner=self.request.user)
class LoanedBooksAllListView(ListView):
	model = Loan
	template_name_suffix = '/book_list_loaned_all'
	context_object_name = 'loaned_books'
	ordering = ['date_due']

	def get_queryset(self):
		return Loan.objects.all()	

class ReturnBook(UserPassesTestMixin, DetailView):
	model = Loan
	template_name = 'library/book/return.html'
	context_object_name = 'loaned_book'

	def test_func(self):
		# Allow users with librarian permissions or is_superuser to return a book
		return self.request.user.has_perm('library.can_mark_returned') or self.request.user.is_superuser

	def get(self, request, *args, **kwargs):
		loaned_book = get_object_or_404(Loan, pk=kwargs['pk'])
		if loaned_book.book.available_copies < loaned_book.book.total_copies:
			return render(request, self.template_name, {'loaned_book': loaned_book})
		else:
			messages.error(request, 'Sorry, this book is not available at the moment.')
			return redirect('library:books')

	def post(self, request, *args, **kwargs):
		loaned_book = get_object_or_404(Loan, pk=kwargs['pk'])
		if self.test_func():
			if loaned_book.book.available_copies < loaned_book.book.total_copies:
				loaned_book.book.available_copies += 1
				loaned_book.date_returned = datetime.datetime.now()
				loaned_book.book.save()
				loaned_book.save()
				messages.success(request, 'You have successfully returned this book.')
			else:
				messages.error(request, 'Sorry, this book is not available at the moment.')
		else:
			messages.error(request, 'You do not have permission to return this book.')
		return redirect('library:books')