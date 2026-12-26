# Query the saved books
import sqlite3

connection = sqlite3.connect("reading.db")


def books_by(author):
    query = "SELECT title FROM books WHERE author = ?"
    rows = connection.execute(query, (author,)).fetchall()
    return [row[0] for row in rows]


summary = "SELECT COUNT(*), AVG(rating) FROM books"
total, average = connection.execute(summary).fetchone()
print("Books:", total, "· average rating:", average)

query = "SELECT title, pages FROM books ORDER BY pages"
for title, pages in connection.execute(query):
    print(f"{title}: {pages} pages")

print(books_by("Flannery O'Connor"))
connection.close()
