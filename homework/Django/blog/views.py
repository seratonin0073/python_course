from django.http import JsonResponse

from .models import Book, Category


def home(request):
	search_term = request.GET.get("q", "")
	books = Book.objects.in_stock()

	if search_term:
		books = books.search(search_term)

	payload = {
		"categories": list(
			Category.objects.with_book_totals().values("name", "slug", "book_total")
		),
		"books": list(
			books.select_related("category").values(
				"title",
				"author",
				"price",
				"stock",
				"category__name",
			)
		),
	}
	return JsonResponse(payload)
