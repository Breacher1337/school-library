
from django.db import models
from datetime import datetime, timedelta
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.utils import timezone

from aclc_library import settings

from django.core.exceptions import ValidationError


# Create your models here.

class Publisher(models.Model):
	name = models.CharField("Publisher's name", max_length=255)
	class Meta:
		ordering = ["-name"]

	def __str__(self):
		return self.name

class Author(models.Model):
	name = models.CharField("Author's name", max_length=200)

	class Meta:
		ordering = ["-name"]

	def __str__(self):
		return self.name
	
class Category(models.Model):
	name = models.CharField("Category's name", max_length=200)
	class Meta:
		ordering = ["-name"]
		verbose_name = "Category"
		verbose_name_plural = "Categories"

	def __str__(self):
		return self.name

class Book(models.Model):
	title = models.CharField(max_length=100)
	authors = models.ManyToManyField(Author, related_name="books")
	publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE, related_name="books")
	published_date = models.DateField()
	isbn = models.CharField("ISBN", max_length=13)
	description = models.TextField()
	thumbnail = models.ImageField(upload_to="book/thumbnails", null=True, blank=True)
	category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="books")
	total_copies = models.PositiveIntegerField(default=1)
	available_copies = models.PositiveIntegerField(default=1)
	loaned_copies = models.PositiveIntegerField(default=0)
	is_available = models.BooleanField(default=True, help_text="Checking this allows users to request a loan the book, while leaving it unchecked will prevent users from requesting a loan of the book.")

	def save(self, *args, **kwargs):
		if self.available_copies == 0:
			self.is_available = False
		else:
			self.is_available = True
		super().save(*args, **kwargs)

	
	def __str__(self):
		return f"""{self.title}"""

class Loan(models.Model):
	book = models.ForeignKey(Book, on_delete=models.CASCADE)
	loaner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="loaned_books")
	date_loaned = models.DateField(auto_now_add=True)
	date_due = models.DateField(default=datetime.now().date() + timedelta(days=14))
	date_returned = models.DateField(null=True, blank=True, help_text="Leave this blank when creating a new loan. Only fill this up when the book is returned.")
	is_returned = models.BooleanField(default=False, help_text="This field is automatically checked when the book is returned. Do not check this manually.")

	class Meta:
		ordering = ["-date_loaned"]


	def save(self, *args, **kwargs):
		if self.date_returned and not self.is_returned:
			self.is_returned = True
			self.book.available_copies += 1
			self.book.loaned_copies -= 1
			self.book.save()

			reservation = Reservation.objects.filter(user=self.loaner, book=self.book).first()
			if reservation:
				reservation.status = 'completed'
				reservation.save()
			self.book.save()

		if self.book.available_copies == 0:
			raise ValidationError("Sorry, this book is not available at the moment.")


		self.book.save()

		super().save(*args, **kwargs)
	


	def __str__(self):
		return f"{self.loaner.username} loaned {self.book}"

class Reservation(models.Model):
	STATUS_CHOICES = (
		('pending', 'Pending'),
		('confirmed', 'Confirmed'),
		('active', 'Active/Ongoing'),
		('completed', 'Completed'),
		('cancelled', 'Cancelled'),
		('no_show', 'No-show'),
		('waiting', 'Waiting/List'),
	)
	
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	book = models.ForeignKey(Book, on_delete=models.CASCADE)
	date_reserved = models.DateField()
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending',
			   				help_text='Setting the reservation status will send an email to the user, informing them of the status of their reservation. Changing the status interminently will send multiple emails to the user! Please be careful when changing the status of a reservation.')
	confirm_email_sent = models.BooleanField(
		default=False,
		help_text="This field is automatically checked when the confirmation email is sent. Do not check this manually."
	)
	cancel_email_sent = models.BooleanField(
		default=False,
		help_text="This field is automatically checked when the cancellation email is sent. Do not check this manually."
	)

	class Meta:
		ordering = ["-date_reserved"]


	def __str__(self):
		return f"{self.user} reserved {self.book}"

	def check_expiry_and_update_status(self):
		if self.date_reserved + timezone.timedelta(days=2) < timezone.now().date():
			self.status = 'cancelled'
			self.save()
			self.send_cancellation_email()

	def send_confirmation_email(self):
		if not self.confirm_email_sent:
			html_message = render_to_string('library/reservation/email_confirm.html', {'instance': self})
			send_mail(
				f'Confirmed book reservation: {self.book.title}',
				message=strip_tags(html_message),
				from_email=settings.EMAIL_HOST_USER,
				recipient_list=[self.user.email],
				fail_silently=False,
				html_message=html_message,
			)
			self.confirm_email_sent = True
			self.save()

			#create new loan
			loan = Loan.objects.create(book=self.book, loaner=self.user)
			loan.save()






	def send_cancellation_email(self):
		if not self.cancel_email_sent:
			html_message = render_to_string('library/reservation/email_cancel.html', {'instance': self})
			send_mail(
				f'Cancelled book reservation: {self.book.title}',
				message=strip_tags(html_message),
				from_email=settings.EMAIL_HOST_USER,
				recipient_list=[self.user.email],
				fail_silently=False,
				html_message=html_message,
			)
			self.cancel_email_sent = True
			self.save()

class Fine(models.Model):
	loan = models.ForeignKey(Loan, on_delete=models.CASCADE)
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	amount = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
	date_incurred = models.DateField(default=datetime.now().date() + timedelta(days=14))

	def __str__(self):
		return f"{self.user} incurred a fine of ₱{self.amount} on {self.date_incurred}"
	
class FinePayment(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	amount = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
	date_paid = models.DateField()

	def __str__(self):
		return f"{self.user} paid ₱{self.amount} on {self.date_paid}"
	
# class BookReview(models.Model):
#     book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="book_reviews")
#     reviewer = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name="reviewed_books")
#     review_date = models.DateField(auto_now_add=True)
#     review = models.TextField()
#     rating = models.IntegerField()
#     APPROVAL_STATUS = (
#         ('p', 'Pending'),
#         ('a', 'Approved'),
#         ('d', 'Denied'),
#     )
#     status = models.CharField(max_length=1, choices=APPROVAL_STATUS, blank=True, default='p', help_text='Book review status')

#     class Meta:
#         ordering = ["review_date"]

#     def __str__(self):
#         return f"{self.book.title} ({self.status})"
	
#     @property
#     def is_pending(self):
#         if self.status == 'p':
#             return True
#         return False
	
#     @property
#     def is_approved(self):
#         if self.status == 'a':
#             return True
#         return False
	
#     @property
#     def is_denied(self):
#         if self.status == 'd':
#             return True
#         return False
	
# class BookReviewComment(models.Model):
#     book_review = models.ForeignKey(BookReview, on_delete=models.CASCADE, related_name="book_review_comments")
#     commenter = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name="commented_reviews")
#     comment_date = models.DateField(auto_now_add=True)
#     comment = models.TextField()

#     class Meta:
#         ordering = ["comment_date"]

#     def __str__(self):
#         return f"{self.book_review.book.title} ({self.commenter.username})"


# book, authors, publisher, published_date, description, isbn, pages, categories, image_link, language