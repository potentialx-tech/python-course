"""Split the bill: who paid what, and who pays whom. All money is in integer cents."""

from dataclasses import dataclass


def split_cents(cents: int, people: list[str]) -> list[int]:
    """Split cents evenly. Leftover cents go one at a time to the first people."""
    if not people:
        raise ValueError("cannot split an amount between nobody")
    if cents <= 0:
        raise ValueError("amount must be greater than zero")
    base, leftover = divmod(cents, len(people))
    return [base + (1 if i < leftover else 0) for i in range(len(people))]


@dataclass
class Expense:
    description: str
    payer: str
    cents: int
    people: list[str]

    def __post_init__(self):
        if not self.people:
            raise ValueError(f"expense {self.description!r} has no people to split between")
        if self.cents <= 0:
            raise ValueError(f"expense {self.description!r} must be more than zero")


def calculate_balances(expenses: list[Expense]) -> dict[str, int]:
    """Balance = what a person paid minus their share. Positive means they are owed."""
    balances: dict[str, int] = {}
    for expense in expenses:
        shares = split_cents(expense.cents, expense.people)
        balances[expense.payer] = balances.get(expense.payer, 0) + expense.cents
        for person, share in zip(expense.people, shares):
            balances[person] = balances.get(person, 0) - share
    return balances


def settle_up(balances: dict[str, int]) -> list[tuple[str, str, int]]:
    """Fewest payments that clear every balance.

    Take the first person who owes or is owed money. Pair them with an
    opposite-sign person and make one payment of the smaller amount, which
    clears one of the two. Recurse on the rest, try every choice of partner,
    and keep the shortest result. Exponential in the number of people, which
    is fine for a dinner-sized group.
    """
    if sum(balances.values()) != 0:
        raise ValueError("balances must add up to zero")
    people = [(name, cents) for name, cents in balances.items() if cents != 0]
    return _fewest_payments(people)


def _fewest_payments(people: list[tuple[str, int]]) -> list[tuple[str, str, int]]:
    if not people:
        return []

    name, cents = people[0]
    best = None
    for k in range(1, len(people)):
        other, other_cents = people[k]
        if (cents > 0) == (other_cents > 0):
            continue  # same side: they can't settle with each other

        amount = min(abs(cents), abs(other_cents))
        direction = 1 if cents > 0 else -1
        if cents < 0:
            payment = (name, other, amount)   # name owes, pays other
        else:
            payment = (other, name, amount)   # name is owed, other pays name

        # Each person's balance after the payment. One of them is now zero.
        new_name = cents - direction * amount
        new_other = other_cents + direction * amount

        rest = people[1:k] + people[k + 1:]
        rest += [(who, amt) for who, amt in ((name, new_name), (other, new_other)) if amt != 0]

        candidate = [payment] + _fewest_payments(rest)
        if best is None or len(candidate) < len(best):
            best = candidate
    return best


def format_money(cents: int) -> str:
    """1234 -> "$12.34", -5334 -> "-$53.34"."""
    sign = "-" if cents < 0 else ""
    dollars, rem = divmod(abs(cents), 100)
    return f"{sign}${dollars}.{rem:02d}"


if __name__ == "__main__":
    friends = ["Ana", "Ben", "Cy", "Dee"]
    expenses = [
        Expense("dinner", payer="Ana", cents=8750, people=friends),
        Expense("taxi", payer="Ben", cents=2300, people=["Ana", "Ben", "Cy"]),
        Expense("drinks", payer="Dee", cents=6100, people=friends),
        Expense("dessert", payer="Cy", cents=1999, people=["Ben", "Cy", "Dee"]),
    ]

    balances = calculate_balances(expenses)
    print("Balances:")
    for name in friends:
        print(f"  {name:<5} {format_money(balances[name]):>10}")

    print("Payments:")
    for payer, payee, cents in settle_up(balances):
        print(f"  {payer} pays {payee} {format_money(cents)}")
