from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Hello!, This is my first web page"

@app.route('/books')
def book():
    return "Here are some books : Harry Potter, The Hobit"

@app.route('/hello/<name>')
def hello_name (name):
    return f"Hello, {name}!"

if __name__== '__main__':
    app.run(debug = True)