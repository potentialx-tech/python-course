import random

import pytest

from bill import Expense, calculate_balances, format_money, settle_up, split_cents


def apply_payments(balances, payments):
    """Helper: apply the payments to the balances and return the result."""
    left = dict(balances)
    for who, to, cents in payments:
        left[who] += cents   # paying reduces what who owes
        left[to] -= cents    # receiving reduces what is owed to to
    return left


# ---------- split_cents ----------

def test_split_even():
    assert split_cents(90, ["Ana", "Ben", "Cy"]) == [30, 30, 30]


def test_split_leftover_cents_go_to_first_people_in_order():
    assert split_cents(100, ["Ana", "Ben", "Cy"]) == [34, 33, 33]


def test_split_two_leftover_cents():
    assert split_cents(10, ["Ana", "Ben", "Cy"]) == [4, 3, 3]


def test_split_fewer_cents_than_people():
    assert split_cents(1, ["Ana", "Ben", "Cy"]) == [1, 0, 0]


def test_split_one_person_gets_everything():
    assert split_cents(4321, ["Ana"]) == [4321]


def test_split_always_sums_to_total_and_differs_by_at_most_one():
    for cents in range(1, 200):
        for n in range(1, 8):
            people = [f"p{i}" for i in range(n)]
            parts = split_cents(cents, people)
            assert len(parts) == n
            assert sum(parts) == cents
            assert max(parts) - min(parts) <= 1
            assert parts == sorted(parts, reverse=True)  # extras go to the front


def test_split_no_people_raises():
    with pytest.raises(ValueError):
        split_cents(100, [])


@pytest.mark.parametrize("cents", [0, -1, -500])
def test_split_zero_or_negative_amount_raises(cents):
    with pytest.raises(ValueError):
        split_cents(cents, ["Ana"])


# ---------- calculate_balances ----------

def test_balances_simple_split():
    expenses = [Expense("dinner", payer="Ana", cents=3000, people=["Ana", "Ben", "Cy"])]
    # Shares are 1000 each. Ana paid 3000, so she is owed 2000.
    assert calculate_balances(expenses) == {"Ana": 2000, "Ben": -1000, "Cy": -1000}


def test_balances_leftover_cents_fall_on_first_people():
    expenses = [Expense("pizza", payer="Ana", cents=100, people=["Ana", "Ben", "Cy"])]
    # Shares are [34, 33, 33].
    assert calculate_balances(expenses) == {"Ana": 66, "Ben": -33, "Cy": -33}


def test_payer_not_among_people_splitting():
    expenses = [Expense("taxi", payer="Ana", cents=1000, people=["Ben", "Cy"])]
    assert calculate_balances(expenses) == {"Ana": 1000, "Ben": -500, "Cy": -500}


def test_balances_accumulate_across_expenses():
    expenses = [
        Expense("dinner", payer="Ana", cents=3000, people=["Ana", "Ben", "Cy"]),
        Expense("drinks", payer="Ben", cents=1200, people=["Ana", "Ben"]),
    ]
    # Dinner: Ana +2000, Ben -1000, Cy -1000. Drinks: Ben +600, Ana -600.
    assert calculate_balances(expenses) == {"Ana": 1400, "Ben": -400, "Cy": -1000}


def test_balances_always_sum_to_zero():
    expenses = [
        Expense("dinner", payer="Ana", cents=3000, people=["Ana", "Ben", "Cy"]),
        Expense("drinks", payer="Ben", cents=1201, people=["Ana", "Ben", "Dee"]),
        Expense("taxi", payer="Dee", cents=777, people=["Cy", "Dee"]),
    ]
    assert sum(calculate_balances(expenses).values()) == 0


def test_no_expenses_gives_empty_balances():
    assert calculate_balances([]) == {}


def test_expense_with_no_people_raises():
    # Written so it passes whether the check lives in Expense or in calculate_balances.
    with pytest.raises(ValueError):
        calculate_balances([Expense("ghost", payer="Ana", cents=500, people=[])])


@pytest.mark.parametrize("cents", [0, -100])
def test_expense_with_zero_or_negative_amount_raises(cents):
    with pytest.raises(ValueError):
        calculate_balances([Expense("oops", payer="Ana", cents=cents, people=["Ana", "Ben"])])


# ---------- settle_up ----------

def test_settle_two_people():
    assert settle_up({"Ana": 500, "Ben": -500}) == [("Ben", "Ana", 500)]


def test_settle_three_people_one_creditor():
    result = settle_up({"Ana": 1000, "Ben": -600, "Cy": -400})
    assert sorted(result) == [("Ben", "Ana", 600), ("Cy", "Ana", 400)]


def test_already_settled_gives_no_payments():
    assert settle_up({"Ana": 0, "Ben": 0}) == []


def test_settlement_zeroes_everyone_out():
    balances = {"Ana": 1000, "Ben": -600, "Cy": -400, "Dee": 300, "Eli": -300}
    payments = settle_up(balances)
    assert apply_payments(balances, payments) == {name: 0 for name in balances}


def test_payments_are_positive_and_between_different_people():
    balances = {"Ana": 1000, "Ben": -600, "Cy": -400, "Dee": 300, "Eli": -300}
    for who, to, cents in settle_up(balances):
        assert cents > 0
        assert who != to


def test_two_independent_pairs_need_two_payments_not_three():
    balances = {"Ana": 500, "Ben": -500, "Cy": 300, "Dee": -300}
    assert len(settle_up(balances)) == 2


def test_random_balances_settle_in_at_most_n_minus_1_payments():
    rng = random.Random(42)  # fixed seed so failures are reproducible
    for _ in range(200):
        n = rng.randint(2, 6)
        values = [rng.randint(-1000, 1000) for _ in range(n - 1)]
        values.append(-sum(values))  # force the balances to sum to zero
        balances = {f"p{i}": v for i, v in enumerate(values)}
        payments = settle_up(balances)
        assert len(payments) <= n - 1
        assert apply_payments(balances, payments) == {name: 0 for name in balances}


# ---------- format_money ----------

@pytest.mark.parametrize(
    "cents, expected",
    [
        (1234, "$12.34"),
        (0, "$0.00"),
        (5, "$0.05"),
        (100, "$1.00"),
        (-5334, "-$53.34"),
        (-5, "-$0.05"),
        (1000000, "$10000.00"),
    ],
)
def test_format_money(cents, expected):
    assert format_money(cents) == expected
