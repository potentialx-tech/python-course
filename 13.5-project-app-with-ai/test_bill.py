import pytest

from bill import (
    Expense,
    calculate_balances,
    format_money,
    settle_up,
    split_cents,
)


def test_split_evenly():
    assert split_cents(300, 3) == [100, 100, 100]


def test_split_with_leftover():
    assert split_cents(100, 3) == [34, 33, 33]


def test_balances_for_one_expense():
    expenses = [Expense("Tacos", "Amy", 300, ["Amy", "Ben", "Cara"])]
    assert calculate_balances(expenses) == {
        "Amy": 200,
        "Ben": -100,
        "Cara": -100,
    }


def test_balances_always_add_up_to_zero():
    expenses = [
        Expense("Pizza", "Amy", 10000, ["Amy", "Ben", "Cara"]),
        Expense("Cab", "Ben", 7001, ["Ben", "Cara"]),
    ]
    assert sum(calculate_balances(expenses).values()) == 0


def test_settle_up_one_expense():
    balances = {"Amy": 200, "Ben": -100, "Cara": -100}
    assert settle_up(balances) == [("Ben", "Amy", 100), ("Cara", "Amy", 100)]


def test_settle_up_leaves_everyone_at_zero():
    balances = {"Amy": 500, "Ben": -300, "Cara": 100, "Dan": -300}
    payments = settle_up(balances)
    for debtor, creditor, cents in payments:
        balances[debtor] += cents
        balances[creditor] -= cents
    assert all(balance == 0 for balance in balances.values())


def test_expense_with_no_people():
    with pytest.raises(ValueError):
        Expense("Nothing", "Amy", 100, [])


def test_expense_with_zero_amount():
    with pytest.raises(ValueError):
        Expense("Nothing", "Amy", 0, ["Amy"])


def test_format_money():
    assert format_money(1234) == "$12.34"
    assert format_money(5) == "$0.05"
    assert format_money(-5334) == "-$53.34"
