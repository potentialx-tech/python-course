# phone book: each name gets a phone number
phonebook = {"Anna": "555-1234", "Mike": "555-9876"}
print(phonebook)
print(phonebook["Anna"])

# add, change and delete
phonebook["Sarah"] = "555-4567"
phonebook["Mike"] = "555-0000"
del phonebook["Anna"]
print(phonebook)

# loop: each pass brings a key and its value
for name, phone in phonebook.items():
    print(f"{name}: {phone}")

# look someone up without crashing
wanted = input("Who are you looking for? ").strip()
print(phonebook.get(wanted, "Not in the phone book."))
