# My first web page with Flask
from flask import Flask, render_template

app = Flask(__name__)

BOOKS = [
    {"title": "Hopscotch", "author": "Julio Cortázar"},
    {"title": "Pedro Páramo", "author": "Juan Rulfo"},
    {"title": "Ficciones", "author": "Jorge Luis Borges"},
]


@app.route("/")
def home():
    return render_template("home.html", books=BOOKS)


@app.route("/hello/<name>")
def hello(name):
    return render_template("hello.html", name=name)


if __name__ == "__main__":
    app.run(debug=True, port=8000)
