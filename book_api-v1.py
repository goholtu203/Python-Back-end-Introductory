from flask import Flask, jsonify

app = Flask(__name__)

books = [
    {"id": 1, "title": "Harry Potter", "author": "J.K. Rowling"},
    {"id": 2, "title": "The Hobbit", "author": "J.R.R. Tolkien"},
    {"id": 3, "title": "Python Basics", "author": "John Smith"}
]

@app.route('/')
def home():
    return """
    <h1> Simmple Book API </h1>
    <p> Visit <a> href="/books"> /books</a> to see all books</p>
    <p> Visit <a> href="/books/1"> /books/1</a> to see book 1</p>
"""
@app.route('/books')
def get_all__books():
    return jsonify(books)
@app.route('/books/<int:book_id>')
def get_one_book(book_id):
    for book in books:
        if book['id'] == book_id:
            return jsonify(book)
        
        
    return jsonify({"Error": "Book not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)