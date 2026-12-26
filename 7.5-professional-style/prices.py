def calculate_total(prices: list[float], tax: float) -> float:
    t = 0.0
    for p in prices:
        t = t + p
    return t * (1 + tax)


def discount(total: float, coupon: str | None) -> float:
    if coupon is None:
        return total
    else:
        return total * 0.9


products = [120, 80.5, 45]
total = calculate_total(products, 0.08)
print("Total with tax:", round(total, 2))
print("With coupon:", round(discount(total, "SAVE10"), 2))
