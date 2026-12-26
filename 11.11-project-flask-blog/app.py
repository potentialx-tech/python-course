# A blog with Flask and SQLite: publish, list and edit
import sqlite3

from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)
DATABASE = "blog.db"
SQL_NEW = "INSERT INTO posts (title, text) VALUES (?, ?)"
SQL_EDIT = "UPDATE posts SET title = ?, text = ? WHERE id = ?"


def query(sql, params=()):
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    with connection:
        rows = connection.execute(sql, params).fetchall()
    connection.close()
    return rows


def find(post_id):
    rows = query("SELECT * FROM posts WHERE id = ?", (post_id,))
    if not rows:
        abort(404)
    return rows[0]


query("""
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        text TEXT NOT NULL
    )
""")


@app.route("/")
def home():
    posts = query("SELECT id, title FROM posts ORDER BY id DESC")
    return render_template("home.html", posts=posts)


@app.route("/post/<int:post_id>")
def view(post_id):
    return render_template("post.html", post=find(post_id))


@app.route("/new", methods=["GET", "POST"])
def new():
    if request.method == "POST":
        data = (request.form["title"], request.form["text"])
        query(SQL_NEW, data)
        return redirect(url_for("home"))
    return render_template("form.html", post=None)


@app.route("/edit/<int:post_id>", methods=["GET", "POST"])
def edit(post_id):
    post = find(post_id)
    if request.method == "POST":
        data = (request.form["title"], request.form["text"], post_id)
        query(SQL_EDIT, data)
        return redirect(url_for("view", post_id=post_id))
    return render_template("form.html", post=post)


if __name__ == "__main__":
    app.run(debug=True, port=8000)
