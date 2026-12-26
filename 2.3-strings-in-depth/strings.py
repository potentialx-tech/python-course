language = "Python"

# Indexes: the position of each character
print(language[0])
print(language[-1])

# Slicing: a piece of the text
print(language[0:2])
print(language[2:])
print(len(language))

# Methods return a new string
email = "  Amy.Clark@Example.COM  "
email = email.strip().lower()
print(email)
print(email.upper())
print(email.replace("amy.clark", "luke.ward"))

# f-strings: variables inside the text
print(f"{language} has {len(language)} letters")
price = 349.5
print(f"Total: {price:.2f}")
