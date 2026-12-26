# How should I dress today?
temperature = float(input("What's the temperature? "))

if temperature >= 85:
    print("It's hot: wear light clothes.")
elif temperature >= 65:
    print("It's nice out.")
else:
    print("It's cold: bring a sweater.")

answer = input("Is it raining? (yes/no) ")
raining = answer.strip().lower() == "yes"

if raining:
    print("Don't forget your umbrella.")
