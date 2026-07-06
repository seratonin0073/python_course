from django.db import models
from django.db.models import Count, Q
from django.utils.text import slugify


class CategoryQuerySet(models.QuerySet):
	def with_book_totals(self):
		return self.annotate(book_total=Count("books"))


class Category(models.Model):
	name = models.CharField(max_length=120, unique=True)
	slug = models.SlugField(max_length=140, unique=True, blank=True)

	objects = CategoryQuerySet.as_manager()

	class Meta:
		ordering = ("name",)

	def save(self, *args, **kwargs):
		if not self.slug:
			self.slug = slugify(self.name)
		super().save(*args, **kwargs)

	def __str__(self) -> str:
		return self.name


class BookQuerySet(models.QuerySet):
	def in_stock(self):
		return self.filter(stock__gt=0)

	def by_category_slug(self, slug: str):
		return self.filter(category__slug=slug)

	def search(self, term: str):
		return self.filter(
			Q(title__icontains=term)
			| Q(author__icontains=term)
			| Q(description__icontains=term)
			| Q(category__name__icontains=term)
		)


class Book(models.Model):
	category = models.ForeignKey(
		Category,
		on_delete=models.CASCADE,
		related_name="books",
	)
	title = models.CharField(max_length=200)
	author = models.CharField(max_length=120)
	price = models.DecimalField(max_digits=10, decimal_places=2)
	description = models.TextField(blank=True)
	stock = models.PositiveIntegerField(default=0)

	objects = BookQuerySet.as_manager()

	class Meta:
		ordering = ("title",)
		constraints = [
			models.UniqueConstraint(
				fields=("category", "title", "author"),
				name="unique_book_per_category_and_author",
			)
		]

	def __str__(self) -> str:
		return f"{self.title} - {self.author}"
