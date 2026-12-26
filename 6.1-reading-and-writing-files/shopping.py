# Save and read a shopping list
shopping = ["Bread", "Milk", "Jalapeños"]

with open("shopping.txt", "w", encoding="utf-8") as file:
    for item in shopping:
        file.write(item + "\n")
print("List saved.")

with open("shopping.txt", "a", encoding="utf-8") as file:
    file.write("Eggs\n")

with open("shopping.txt", encoding="utf-8") as file:
    for line in file:
        print("-", line.strip())
