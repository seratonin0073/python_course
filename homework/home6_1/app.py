from flask import Flask, render_template, request


app = Flask(__name__)


BOOKS = [
	{
		"title": "Atomic Habits",
		"author": "James Clear",
		"genre": "Self-development",
	},
	{
		"title": "Clean Code",
		"author": "Robert C. Martin",
		"genre": "Programming",
	},
	{
		"title": "The Hobbit",
		"author": "J. R. R. Tolkien",
		"genre": "Fantasy",
	},
	{
		"title": "CLR via C#",
        "author": "Jeffrey Richter",
        "genre": "Programming",
    }
]


@app.route("/")
def index():
	return render_template("index.html", books_count=len(BOOKS))


@app.route("/items")
def items():
	return render_template("items.html", books=BOOKS)


@app.route("/reserve", methods=["GET", "POST"])
def booking():
	reader_name = None
	book_title = None

	if request.method == "POST":
		reader_name = request.form.get("name", "").strip()
		book_title = request.form.get("book_title", "").strip()

	return render_template(
		"reserve.html",
		reader_name=reader_name,
		book_title=book_title,
		books=BOOKS,
	)


if __name__ == "__main__":
	app.run(debug=True)
