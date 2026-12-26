import random

secret = random.randint(1, 100)
print("I'm thinking of a number from 1 to 100. You have 7 attempts.")

for attempt in range(1, 8):
    guess = int(input(f"Attempt {attempt}: "))

    if guess < 1 or guess > 100:
        print("That number isn't between 1 and 100.")
        continue

    if guess < secret:
        print("Higher.")
    elif guess > secret:
        print("Lower.")
    else:
        print(f"You got it in {attempt} attempts!")
        break
else:
    print(f"Out of attempts. It was {secret}.")
