import random

# the computer picks a number from 1 to 100
secret = random.randint(1, 100)
guess = 0
attempts = 0

print("I'm thinking of a number from 1 to 100.")

while guess != secret:
    guess = int(input("Your guess: "))
    attempts += 1

    if guess < secret:
        print("Higher.")
    elif guess > secret:
        print("Lower.")
    else:
        print(f"You got it in {attempts} attempts!")
