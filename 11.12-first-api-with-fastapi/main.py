# My first API with FastAPI
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

BOOKS = [
    {"id": 1, "title": "Hopscotch", "year": 1963},
    {"id": 2, "title": "Ficciones", "year": 1944},
    {"id": 3, "title": "Pedro Páramo", "year": 1955},
]


class NewBook(BaseModel):
    title: str
    year: int


@app.get("/")
def home():
    return {"message": "Hello from FastAPI"}


@app.get("/books")
def list_books(since: int | None = None):
    if since is None:
        return BOOKS
    return [book for book in BOOKS if book["year"] >= since]


@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in BOOKS:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


@app.post("/books", status_code=201)
def add_book(book: NewBook):
    new = {"id": len(BOOKS) + 1, **book.model_dump()}
    BOOKS.append(new)
    return new
