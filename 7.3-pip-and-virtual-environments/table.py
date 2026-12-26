from tabulate import tabulate

expenses = [
    ["Rent", 1500],
    ["Food", 600],
    ["Transport", 180],
    ["Internet", 60],
]
print(tabulate(expenses, headers=["Item", "Amount"]))
