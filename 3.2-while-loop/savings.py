goal = 100
savings = 0

while savings < goal:
    deposit = int(input("How much are you saving today? "))
    savings += deposit
    print(f"So far: {savings} of {goal}.")

print("You reached your goal!")
