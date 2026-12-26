# Save books in an SQLite database
import sqlite3

SQL_TABLE = """
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        pages INTEGER,
        rating INTEGER
    )
"""
SQL_ADD = """
    INSERT INTO books (title, author, pages, rating)
    VALUES (?, ?, ?, ?)
"""
books = [
    ("Hopscotch", "Julio Cortázar", 600, 5),
    ("Pedro Páramo", "Juan Rulfo", 124, 5),
    ("Wise Blood", "Flannery O'Connor", 236, 4),
    ("Ficciones", "Jorge Luis Borges", 174, 4),
]

connection = sqlite3.connect("reading.db")
connection.execute(SQL_TABLE)
with connection:
    connection.executemany(SQL_ADD, books)
print("Saved:", len(books))
connection.close()
