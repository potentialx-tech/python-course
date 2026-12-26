# input() always returns text
name = input("What's your name? ")
print(f"Hi, {name}")

# Numbers the person types
apples = int(input("How many apples do you have? "))
bought = int(input("How many did you buy today? "))
print(f"Now you have {apples + bought} apples")

# float() for numbers with decimals
height = float(input("How tall are you in meters? "))
print(f"In centimeters: {height * 100}")
