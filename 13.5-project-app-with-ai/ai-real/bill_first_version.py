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
    """Greedy settlement: match the largest debt with the largest credit, repeat."""
    owed = [[name, amt] for name, amt in sorted(
        ((n, a) for n, a in balances.items() if a > 0), key=lambda x: (-x[1], x[0]))]
    owing = [[name, -amt] for name, amt in sorted(
        ((n, a) for n, a in balances.items() if a < 0), key=lambda x: (-x[1], x[0]))]

    payments: list[tuple[str, str, int]] = []
    i = j = 0
    while i < len(owing) and j < len(owed):
        payer, debt = owing[i]
        payee, credit = owed[j]
        pay = min(debt, credit)
        payments.append((payer, payee, pay))
        owing[i][1] -= pay
        owed[j][1] -= pay
        if owing[i][1] == 0:
            i += 1
        if owed[j][1] == 0:
            j += 1
    return payments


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
