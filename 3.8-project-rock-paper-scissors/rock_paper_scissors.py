import random

wins = 0
losses = 0
ties = 0

print("Rock, paper or scissors. Type quit to stop.")

while True:
    move = input("Your move: ").strip().lower()
    if move == "quit":
        break
    if move != "rock" and move != "paper" and move != "scissors":
        print("That move doesn't exist.")
        continue

    # the computer picks: 1 is rock, 2 is paper and 3 is scissors
    number = random.randint(1, 3)
    if number == 1:
        computer = "rock"
    elif number == 2:
        computer = "paper"
    else:
        computer = "scissors"
    print(f"The computer picked {computer}.")

    rock_wins = move == "rock" and computer == "scissors"
    paper_wins = move == "paper" and computer == "rock"
    scissors_wins = move == "scissors" and computer == "paper"

    if move == computer:
        print("Tie.")
        ties += 1
    elif rock_wins or paper_wins or scissors_wins:
        print("You win this round!")
        wins += 1
    else:
        print("The computer wins.")
        losses += 1

    print(f"You {wins}, computer {losses}, ties {ties}")

print("Thanks for playing.")
