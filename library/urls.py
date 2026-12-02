from django.urls import path

from . import views

app_name = 'library'
urlpatterns = [
    path('', views.index, name='index'),
    path('search/' , views.SearchBooksListView.as_view(), name='search_results'),
    path('books/', views.BookListView.as_view(), name='books'),
    path('books/<int:pk>', views.BookDetailView.as_view(), name='book_detail'),
    path('mybooks/', views.LoanedBooksByUserListView.as_view(), name='my_loaned'),
    path('loaned/', views.LoanedBooksAllListView.as_view(), name='all_loaned'),
    path('authors/', views.AuthorListView.as_view(), name='authors'),
    path('authors/<int:pk>', views.AuthorDetailView.as_view(), name='author_detail'),

    path('publishers/', views.PublisherListView.as_view(), name='publishers'),
    path('publishers/<int:pk>', views.PublisherDetailView.as_view(), name='publisher_detail'),

    path('categories/', views.CategoryListView.as_view(), name='categories'),
    path('categories/<int:pk>', views.CategoryDetailView.as_view(), name='category_detail'),

    path('loan/<int:pk>/return/', views.ReturnBook.as_view(), name='return_book'),
]
