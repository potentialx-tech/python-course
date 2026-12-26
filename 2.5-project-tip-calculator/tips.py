# Tip calculator: split the bill among friends

# 1. Get the data
bill = float(input("Bill total: "))
percentage = int(input("Tip percentage (10, 15, 20): "))
people = int(input("How many people? "))

# 2. Calculate
tip = bill * percentage / 100
total = bill + tip
per_person = total / people

# 3. Show the result
print(f"Tip: {tip:.2f}")
print(f"Total with tip: {total:.2f}")
print(f"Each person pays: {per_person:.2f}")
