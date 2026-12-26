# Shop: Optional, generics and Protocol
from dataclasses import dataclass
from typing import Protocol


def price_of(prices: dict[str, float], name: str) -> float | None:
    return prices.get(name)


prices = {"bread": 2.5, "milk": 3.0}
price = price_of(prices, "coffee")
if price is None:
    print("We're out of coffee.")
else:
    print(f"With discount: {price * 0.9}")


def first[T](items: list[T]) -> T:
    return items[0]


print(first(["bread", "milk"]).upper())


class Describable(Protocol):
    def describe(self) -> str: ...


@dataclass
class Product:
    name: str
    price: float

    def describe(self) -> str:
        return f"{self.name}: ${self.price}"


@dataclass
class Customer:
    name: str

    def describe(self) -> str:
        return f"Customer: {self.name}"


def show(things: list[Describable]) -> None:
    for thing in things:
        print(thing.describe())


show([Product("bread", 2.5), Customer("Ana")])
