import pandas as pd
import matplotlib.pyplot as plt

sales = pd.read_csv("sales.csv")
sales["revenue"] = sales["units"] * sales["price"]
print(sales.head(3))

by_month = sales.groupby("month")["revenue"].sum()
order = ["jan", "feb", "mar", "apr", "may", "jun"]
by_month = by_month.reindex(order)
print(by_month)
by_branch = sales.groupby("branch")["revenue"].sum()
by_branch = by_branch.sort_values()
by_product = sales.groupby("product")["units"].sum()
total = sales["revenue"].sum()
growth = (by_month.iloc[-1] / by_month.iloc[0] - 1) * 100
print(f"Total revenue: {total:,}")
print(f"Growth from jan to jun: {growth:.1f}%")
print("Best branch:", by_branch.index[-1])

fig, axes = plt.subplots(2, 2, figsize=(12, 7))
fig.suptitle("Sales dashboard · January to June", fontsize=16)
ax = axes[0, 0]
ax.plot(by_month.index, by_month.values, marker="o")
ax.set_title(f"Revenue by month: up {growth:.0f}%")

ax = axes[0, 1]
colors = ["#b0b0b0"] * len(by_branch)
colors[-1] = "#e4572e"
ax.barh(by_branch.index, by_branch.values, color=colors)
ax.set_title(f"{by_branch.index[-1]} is the top-selling branch")

ax = axes[1, 0]
ax.bar(by_product.index, by_product.values)
ax.set_title("Units sold by product")
ax = axes[1, 1]
ax.axis("off")
ax.text(0.5, 0.55, f"{total:,}", fontsize=40, ha="center")
ax.text(0.5, 0.35, "six-month revenue", fontsize=14, ha="center")
fig.tight_layout()
fig.savefig("dashboard.png", dpi=150)
print("Saved dashboard.png")
plt.show()
