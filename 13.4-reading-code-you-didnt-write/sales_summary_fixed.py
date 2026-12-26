from collections import Counter, defaultdict

SALES = [
    ("2026-11-02", "coffee", 3),
    ("2026-11-02", "bagel", 5),
    ("2026-11-03", "coffee", 2),
    ("2026-11-03", "tea", 1),
    ("2026-11-04", "bagel", 4),
    ("2026-11-04", "coffee", 6),
]


def by_day(sales):
    """Add up the items sold on each date."""
    days = defaultdict(int)
    for date, _, quantity in sales:
        days[date] += quantity
    return dict(days)


def best_sellers(sales, n=2):
    """Return the n products with the most items sold."""
    counts = Counter()
    for _, product, quantity in sales:
        counts[product] += quantity
    return counts.most_common(n)


def record(sale, history=None):
    """Add the sale to the history; with no history, start a new one."""
    if history is None:
        history = []
    history.append(sale)
    return history


if __name__ == "__main__":
    print(by_day(SALES))
    print(best_sellers(SALES))

    morning_register = record(("2026-11-05", "coffee", 2))
    afternoon_register = record(("2026-11-05", "bagel", 1))
    print("Morning:", morning_register)
    print("Afternoon:", afternoon_register)
