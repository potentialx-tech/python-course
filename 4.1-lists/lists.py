# the grocery list
groceries = ["milk", "bread", "eggs"]
print(groceries)
print(groceries[0])
print(groceries[-1])
print(len(groceries))

# change and add
groceries[1] = "whole wheat bread"
groceries.append("coffee")
groceries.insert(0, "rice")
print(groceries)

# take things out
groceries.remove("eggs")
last = groceries.pop()
print(f"Removed {last}.")
print(groceries)

# sort and loop
groceries.sort()
for item in groceries:
    print(f"- {item}")

if "milk" in groceries:
    print("Don't forget the milk.")
