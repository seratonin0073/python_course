from django.contrib import admin

from .models import Book, Category


class BookInline(admin.TabularInline):
	model = Book
	extra = 1
	fields = ("title", "author", "price", "stock")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
	list_display = ("name", "slug", "book_count")
	search_fields = ("name", "slug")
	prepopulated_fields = {"slug": ("name",)}
	inlines = (BookInline,)

	def get_queryset(self, request):
		return super().get_queryset(request).with_book_totals()

	@admin.display(ordering="book_total", description="Books")
	def book_count(self, obj: Category) -> int:
		return obj.book_total


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
	list_display = ("title", "author", "category", "price", "stock")
	list_filter = ("category", "author")
	search_fields = ("title", "author", "description", "category__name")
	list_select_related = ("category",)
	ordering = ("title",)
