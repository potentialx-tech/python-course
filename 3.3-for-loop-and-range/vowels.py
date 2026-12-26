sentence = "learning python is fun"
vowels = 0

for letter in sentence:
    if letter in "aeiou":
        vowels += 1

print(f"The sentence has {vowels} vowels.")
