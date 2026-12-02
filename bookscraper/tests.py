from django.test import TestCase

from .forms import BookForm
# Create your tests here.


class TestBookForm(TestCase):

    def test_form(self):
        form = BookForm()
        self.assertTrue(form.is_valid())

    def test_title(self):
        form = BookForm()
        self.assertTrue(form.fields['title'].required)

    def test_authors(self): 
        form = BookForm(data={'authors': 'Jorge Luis Borges'})
        self.assertTrue(form.fields['authors'].required)

    def test_isbn(self):
        form = BookForm()
        self.assertTrue(form.fields['isbn'].required)

    def test_publisher(self):
        form = BookForm()
        self.assertTrue(form.fields['publisher'].required)

    def test_publication_date(self):
        form = BookForm()
        self.assertTrue(form.fields['publication_date'].required)

    def test_book_cover(self):
        form = BookForm()
        self.assertTrue(form.fields['book_cover'].required)

    def test_book_form(self):
        form = BookForm(data={
        'title': 'The Book of Life',
        'authors': 'Jorge Luis Borges',
        'publisher': 'Random House',
        'publication_date': '2018-09-01',
        'isbn': '9780812995343',
        'description': 'A collection of short stories by Jorge Luis Borges',
        'book_cover': 'https://books.google.com/books/content?id=7q3eDwAAQBAJ&printsec=frontcover&img=1&zoom=1&edge=curl&source=gbs_api'
    })
        self.assertTrue(form.is_valid())

    def test_isbn_is_empty(self):
        form = BookForm(data={
        'title': 'The Book of Life',
        'authors': 'Jorge Luis Borges',
        'publisher': 'Random House',
        'publication_date': '2018-09-01',
        'isbn': '',
        'description': 'A collection of short stories by Jorge Luis Borges',
        'book_cover': 'https://books.google.com/books/content?id=7q3eDwAAQBAJ&printsec=frontcover&img=1&zoom=1&edge=curl&source=gbs_api'
    })
        self.assertFalse(form.is_valid())