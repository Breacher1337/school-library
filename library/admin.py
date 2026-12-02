from django.contrib.admin import ModelAdmin, register

from django.db import models
# Register your models here.

from django_select2.forms import Select2Widget

from .models import Book, Author, Publisher, Category, Loan, Reservation, Fine, FinePayment

# Register your models here.
@register(Book)
class BookAdmin(ModelAdmin):
	list_display = ("title", "publisher", "isbn", "category", "total_copies", "available_copies", "loaned_copies", "is_available")
	list_filter = ("publisher", "category", "is_available")
	search_fields = ("publisher__name", "category__name", "title", "isbn"),
	icon_name = "book"
	
	autocomplete_fields = ["authors", "publisher", "category"]


	
@register(Author)
class AuthorAdmin(ModelAdmin):
	list_display = ("name",)
	icon_name = "person"
	search_fields = ("name",)

@register(Publisher)
class PublisherAdmin(ModelAdmin):
	list_display = ("name",)
	icon_name = "business"
	search_fields = ("name",)

@register(Category)
class CategoryAdmin(ModelAdmin):
	list_display = ("name",)
	icon_name = "category"
	search_fields = ("name",)

@register(Loan)
class LoanAdmin(ModelAdmin):
	list_display = ("book", "loaner", "date_loaned", "date_due", "date_returned")
	list_filter = ("date_loaned", "date_due", "date_returned")
	search_fields = ("book__title", "loaner__username")
	icon_name = "bookmarks"
	autocomplete_fields = ["book", "loaner"]

	exclude = ("is_returned",)	
@register(Reservation)
class ReservationAdmin(ModelAdmin):
	list_display = ("user", "book", "date_reserved", "status")
	list_filter = ("date_reserved", "status")
	search_fields = ("user__username", "book__title")
	icon_name = "bookmark"
	exclude = ("confirm_email_sent", "cancel_email_sent",)

	autocomplete_fields = ["user", "book"]

