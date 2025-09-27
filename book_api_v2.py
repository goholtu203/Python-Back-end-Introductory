from flask import Flask, jsonify, request
import random

app = Flask(__name__)

books = [
    {"id": 1, "title": "Harry Potter", "author": "J.K. Rowling"},
    {"id": 2, "title": "The Hobbit", "author": "J.R.R. Tolkien"}
]

@app.route('/books', methods= ['GET'])
def get_all_books():
    return jsonify(books)

@app.route ('/books', methods = ['POST'])
def add_new_book():
    new_book = {
        "id": len(books)+1,
        "title": request.json.get('title', 'Unknown Title'),
        "author": request.json.get('author', 'Unknown Author')
    }

    books.append(new_book)
    return jsonify({"message":"Book added!", "book": new_book})

@app.route('/books/random')
def random_book():
    book = random.choice(books)
    return jsonify(book)

@app.route('/books/count')
def count_books():
    return jsonify({"total_books": len(books)})
if __name__ == '__main__':
    app.run(debug=True)

