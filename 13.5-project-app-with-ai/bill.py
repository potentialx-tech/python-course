"""Split the bill: who pays whom after a night out."""

from dataclasses import dataclass


@dataclass
class Expense:
    description: str
    paid_by: str
    cents: int
    split_between: list[str]

    def __post_init__(self):
        if self.cents <= 0:
            raise ValueError(
                f"{self.description}: the amount must be more than zero"
            )
        if not self.split_between:
            raise ValueError(f"{self.description}: nobody to split it between")


def split_cents(cents: int, people: int) -> list[int]:
    """Nearly equal shares; leftover cents go out one at a time."""
    base, leftover = divmod(cents, people)
    return [base + 1 if i < leftover else base for i in range(people)]


def calculate_balances(expenses: list[Expense]) -> dict[str, int]:
    """What each person paid minus their share."""
    balances = {}
    for expense in expenses:
        balances[expense.paid_by] = (
            balances.get(expense.paid_by, 0) + expense.cents
        )
        shares = split_cents(expense.cents, len(expense.split_between))
        for person, share in zip(expense.split_between, shares):
            balances[person] = balances.get(person, 0) - share
    return balances


def settle_up(balances: dict[str, int]) -> list[tuple[str, str, int]]:
    """Payments that bring everyone to zero, biggest debts first."""
    debtors = sorted(
        (
            [person, -balance]
            for person, balance in balances.items()
            if balance < 0
        ),
        key=lambda pair: -pair[1],
    )
    creditors = sorted(
        (
            [person, balance]
            for person, balance in balances.items()
            if balance > 0
        ),
        key=lambda pair: -pair[1],
    )
    payments = []
    i = j = 0
    while i < len(debtors) and j < len(creditors):
        amount = min(debtors[i][1], creditors[j][1])
        payments.append((debtors[i][0], creditors[j][0], amount))
        debtors[i][1] -= amount
        creditors[j][1] -= amount
        if debtors[i][1] == 0:
            i += 1
        if creditors[j][1] == 0:
            j += 1
    return payments


def format_money(cents: int) -> str:
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}${cents // 100}.{cents % 100:02d}"


if __name__ == "__main__":
    expenses = [
        Expense("Tacos", "Amy", 48000, ["Amy", "Ben", "Cara", "Dan"]),
        Expense("Gas", "Ben", 30000, ["Amy", "Ben", "Cara", "Dan"]),
        Expense("Ice cream", "Cara", 10000, ["Ben", "Cara", "Dan"]),
    ]
    balances = calculate_balances(expenses)
    for person, balance in balances.items():
        print(f"{person}: {format_money(balance)}")
    print()
    for debtor, creditor, cents in settle_up(balances):
        print(f"{debtor} pays {creditor} {format_money(cents)}")
