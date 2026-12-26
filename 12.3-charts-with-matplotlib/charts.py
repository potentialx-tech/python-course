import pandas as pd
import matplotlib.pyplot as plt

expenses = pd.read_csv("expenses.csv")
by_category = expenses.groupby("category")["amount"].sum()

by_category = by_category.sort_values()
colors = ["#b0b0b0"] * len(by_category)
colors[-1] = "#e4572e"

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(by_category.index, by_category.values, color=colors)
ax.set_title("Food is my biggest expense this month")
ax.set_xlabel("Monthly total")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("expenses_by_category.png", dpi=150)
print("Saved expenses_by_category.png")

# How spending built up over the month
expenses["date"] = pd.to_datetime(expenses["date"])
expenses["running"] = expenses["amount"].cumsum()
fig2, ax2 = plt.subplots(figsize=(8, 4.5))
ax2.plot(expenses["date"], expenses["running"], marker="o")
ax2.axvline(pd.Timestamp("2026-10-15"), color="gray", linestyle="--")
ax2.set_title("Two thirds of the spending, in the first half")
ax2.set_ylabel("Running total")
ax2.spines[["top", "right"]].set_visible(False)
fig2.autofmt_xdate()
fig2.tight_layout()
fig2.savefig("running_total.png", dpi=150)
print("Saved running_total.png")
plt.show()
