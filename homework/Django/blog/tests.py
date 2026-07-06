from decimal import Decimal

from django.test import TestCase

from .models import Book, Category


class BookQuerySetTests(TestCase):
	@classmethod
	def setUpTestData(cls):
		fiction = Category.objects.create(name="Fiction")
		python = Category.objects.create(name="Python")

		Book.objects.create(
			category=fiction,
			title="Dune",
			author="Frank Herbert",
			price=Decimal("399.00"),
			description="Sci-fi classic.",
			stock=5,
		)
		Book.objects.create(
			category=python,
			title="Learning Django",
			author="William Vincent",
			price=Decimal("550.00"),
			description="Guide for Django beginners.",
			stock=0,
		)

	def test_in_stock_returns_only_available_books(self):
		books = Book.objects.in_stock()

		self.assertEqual(books.count(), 1)
		self.assertEqual(books.first().title, "Dune")

	def test_search_uses_q_objects(self):
		books = Book.objects.search("django")

		self.assertEqual(books.count(), 1)
		self.assertEqual(books.first().author, "William Vincent")

	def test_category_annotation_counts_books(self):
		categories = Category.objects.with_book_totals()
		python_category = categories.get(name="Python")

		self.assertEqual(python_category.book_total, 1)
