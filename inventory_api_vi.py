from flask import Flask, jsonify

db =[
     {"id": 1, "item": "Laptop", "price": 70000},
    {"id": 2, "item": "Shoe", "price": 15000},
    {"id": 3, "item": "Wrisk Watch", "price": 25000}
]

app = Flask(__name__)

@app.route('/')
def home():
    return """
        <h1>Welcome to Splendour Inventory </h1>

        <p> TO visit our store click <a href="/store">here</a> now!!</P
        <p> TO visit search an item in store click <a href="/store/Laptop">here</a> now!!</P>

    """
@app.route('/store')
def store():
    if not db:
        return "No stock in store yet"
    else:
        return jsonify(db)
@app.route('/store/<name>')
def search_item(name):
    for product in db:
        if product['item'] == name:
            return jsonify(product)
    return "Product does not exist"
    

if __name__ == '__main__':
    app.run(debug=True)