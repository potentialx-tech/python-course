# Share candy without crashing


def ask_int(message):
    while True:
        text = input(message)
        try:
            return int(text)
        except ValueError:
            print(f"'{text}' is not a whole number. Try again.")


candies = ask_int("Candies to share: ")
kids = ask_int("How many kids?: ")

try:
    each = candies // kids
except ZeroDivisionError:
    print("You can't share candy among zero kids.")
else:
    print(f"Each kid: {each}. Left over: {candies % kids}.")
finally:
    print("Thanks for using the candy sharer.")
