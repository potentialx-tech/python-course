import random

words = ["python", "loop", "list", "tuple", "variable"]
secret = random.choice(words)
used = set()
lives = 6

print("Welcome to hangman! You have 6 lives.")

while lives > 0:
    # Build the board: the letter if it's been guessed, an underscore if not
    board = ""
    for letter in secret:
        if letter in used:
            board += letter + " "
        else:
            board += "_ "
    print(board)

    if "_" not in board:
        print("You win! The word was", secret)
        break

    guess = input("Letter: ").lower()

    if guess in used:
        print("You already used that letter.")
        continue
    used.add(guess)

    if guess in secret:
        print("It's in the word!")
    else:
        lives -= 1
        print(f"Not in the word. Lives: {lives}")
else:
    print("You've been hanged. The word was", secret)
