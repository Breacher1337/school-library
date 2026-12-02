from django.test import TestCase
from django.utils import timezone
from django.shortcuts import reverse

from .models import Book, Author, Publisher, Category, Borrow, BorrowRequest

import datetime

# Create your tests here.
class BookModelTests(TestCase):

    def test_title(self):
        book = Book(title="The Great Gatsby")
        self.assertEqual(book.title, "The Great Gatsby")

    def was_published_recently_with_future_book(self):
        """
        was_published_recently() returns False for books whose publication_date
        is in the future.
        """
        future_book = Book(publication_date=timezone.now() + datetime.timedelta(days=30))
        self.assertIs(future_book.was_published_recently(), False)

    def was_published_recently_with_old_book(self):
        """
        was_published_recently() returns False for books whose publication_date
        is older than 1 day.
        """
        old_book = Book(publication_date=timezone.now() - datetime.timedelta(days=1, seconds=1))
        self.assertIs(old_book.was_published_recently(), False)

    def was_published_recently_with_recent_book(self):
        """
        was_published_recently() returns True for books whose publication_date
        is within the last day.
        """
        recent_book = Book(publication_date=timezone.now() - datetime.timedelta(hours=23, minutes=59, seconds=59))
        self.assertIs(recent_book.was_published_recently(), True)

    def test_no_books(self):
        """
        If no books exist, an appropriate message is displayed.
        """
        response = self.client.get(reverse('library:books'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Looks like there are no books available.")
        self.assertQuerysetEqual(response.context['all_books'], [])

    def test_no_title(self):
        """
        If no title is provided, an appropriate message is displayed.
        """
        book = Book(title="")
        self.assertEqual(book.title, "")




class AuthorModelTests(TestCase):
    
        def test_name(self):
            author = Author(name="F. Scott Fitzgerald")
            self.assertEqual(author.name, "F. Scott Fitzgerald")

        def test_no_name(self):
            """
            If no name is provided, an appropriate message is displayed.
            """
            author = Author(name="")
            self.assertEqual(author.name, "")

        def test_no_author(self):
            """
            If no author exists, an appropriate message is displayed.
            """
            response = self.client.get(reverse('library:authors'))
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, "No authors are available.")
            self.assertQuerysetEqual(response.context['all_authors'], [])


class PublisherModelTests(TestCase):
    
        def test_name(self):
            publisher = Publisher(name="Scribner")
            self.assertEqual(publisher.name, "Scribner")

    
        def test_no_name(self):
            """
            If no name is provided, an appropriate message is displayed.
            """
            publisher = Publisher(name="")
            self.assertEqual(publisher.name, "")

        def test_no_publisher(self):
            """
            If no publisher exists, an appropriate message is displayed.
            """
            response = self.client.get(reverse('library:publishers'))
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, "No publishers are available.")
            self.assertQuerysetEqual(response.context['all_publishers'], [])

class BorrowRequestModelTests(TestCase):
        
            def test_borrower(self):
                borrower = BorrowRequest(borrower="John Smith")
                self.assertEqual(borrower.borrower, "John Smith")
    
            def test_no_borrower(self):
                """
                If no borrower is provided, an appropriate message is displayed.
                """
                borrower = BorrowRequest(borrower="")
                self.assertEqual(borrower.borrower, "")
    
            def test_no_borrower(self):
                """
                If no borrower exists, an appropriate message is displayed.
                """
                response = self.client.get(reverse('library:borrow_requests'))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, "No borrow requests are available.")
                self.assertQuerysetEqual(response.context['all_borrow_requests'], [])
            
            def test_borrower_accepted(self):
                borrower = BorrowRequest(borrower="John Smith", accepted=True)
                self.assertEqual(borrower.accepted, True)

            def test_borrower_not_accepted(self):
                borrower = BorrowRequest(borrower="John Smith", accepted=False)
                self.assertEqual(borrower.accepted, False)

            def test_borrower_accepted_then_not_accepted(self):
                borrower = BorrowRequest(borrower="John Smith", accepted=True)
                borrower.accepted = False
                self.assertRaises(borrower.accepted, False)