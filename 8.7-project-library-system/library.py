from dataclasses import dataclass, field


class LoanError(Exception):
    pass


@dataclass
class Book:
    code: str
    title: str
    available: bool = True

    def __str__(self):
        status = "available"
        if not self.available:
            status = "on loan"
        return f"{self.code} · {self.title} · {status}"


@dataclass
class Member:
    name: str
    books: list[Book] = field(default_factory=list)


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, book):
        self.books[book.code] = book

    def register(self, name):
        self.members[name] = Member(name)

    def lend(self, code, name):
        book = self.books[code]
        member = self.members[name]
        if not book.available:
            raise LoanError(f"{book.title} is already on loan")
        if len(member.books) >= 2:
            raise LoanError(f"{name} already has 2 books")
        book.available = False
        member.books.append(book)

    def give_back(self, code, name):
        book = self.books[code]
        self.members[name].books.remove(book)
        book.available = True

    def catalog(self):
        for book in self.books.values():
            print(book)


def try_lend(library, code, name):
    try:
        library.lend(code, name)
        print(f"Loan: {code} to {name}")
    except LoanError as error:
        print("Couldn't lend:", error)


library = Library()
library.add_book(Book("B1", "The North Lighthouse"))
library.add_book(Book("B2", "Maps of Water"))
library.add_book(Book("B3", "The House of Compasses"))
library.register("Anna")
library.register("Leo")
try_lend(library, "B1", "Anna")
try_lend(library, "B1", "Leo")
try_lend(library, "B2", "Anna")
try_lend(library, "B3", "Anna")
library.give_back("B1", "Anna")
try_lend(library, "B1", "Leo")
library.catalog()
