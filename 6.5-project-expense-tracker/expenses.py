# Expense tracker saved to a CSV
import csv

FILE_NAME = "expenses.csv"
COLUMNS = ["category", "item", "amount"]


def load_expenses():
    expenses = []
    try:
        with open(FILE_NAME, encoding="utf-8", newline="") as file:
            for row in csv.DictReader(file):
                row["amount"] = float(row["amount"])
                expenses.append(row)
    except FileNotFoundError:
        pass
    return expenses


def save_expenses(expenses):
    with open(FILE_NAME, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(expenses)


def ask_expense():
    category = input("Category: ")
    item = input("Item: ")
    while True:
        try:
            amount = float(input("Amount: "))
            break
        except ValueError:
            print("Type just the number, for example 12.50")
    return {"category": category, "item": item, "amount": amount}


def summary(expenses):
    by_category = {}
    total = 0
    for expense in expenses:
        cat = expense["category"]
        by_category[cat] = by_category.get(cat, 0) + expense["amount"]
        total += expense["amount"]
    for cat, subtotal in by_category.items():
        print(f"{cat}: {subtotal:.2f}")
    print(f"Total: {total:.2f}")


expenses = load_expenses()
print(f"You have {len(expenses)} saved expenses.")

while True:
    option = input("1) Add  2) Summary  3) Quit: ")
    if option == "1":
        expenses.append(ask_expense())
        save_expenses(expenses)
        print("Expense added.")
    elif option == "2":
        summary(expenses)
    elif option == "3":
        break
    else:
        print("Invalid option.")
