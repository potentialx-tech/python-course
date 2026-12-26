import pandas as pd

expenses = pd.read_csv("expenses.csv")
print(expenses.head())
print(expenses.shape)

total = expenses["amount"].sum()
print("Month total:", total)

big = expenses[expenses["amount"] > 600]
print(big)

is_food = expenses["category"] == "food"
is_pricey = expenses["amount"] > 500
print(expenses[is_food & is_pricey])

by_category = expenses.groupby("category")["amount"].sum()
by_category = by_category.sort_values(ascending=False)
print(by_category)
print((by_category / total * 100).round(1))
by_category.to_csv("summary.csv")
print("Saved summary.csv")
