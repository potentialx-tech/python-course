# Personal journal saved as JSON
import json

FILE_NAME = "journal.json"


def load():
    try:
        with open(FILE_NAME, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save(entries):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(entries, file, indent=2, ensure_ascii=False)


def show(number, entry):
    print(f"{number}. [{entry['date']}] {entry['text']}")


def search(entries, word):
    found = 0
    for i in range(len(entries)):
        if word.lower() in entries[i]["text"].lower():
            show(i + 1, entries[i])
            found += 1
    if found == 0:
        print("Nothing found.")


def edit(entries):
    try:
        number = int(input("Entry number: "))
    except ValueError:
        print("Type a number.")
        return
    if not 1 <= number <= len(entries):
        print("That number doesn't exist.")
        return
    entries[number - 1]["text"] = input("New text: ")
    save(entries)
    print("Entry edited.")


entries = load()
while True:
    option = input("1) Write 2) View 3) Search 4) Edit 5) Quit: ")
    if option == "1":
        date = input("Date: ")
        text = input("What happened today?: ")
        entries.append({"date": date, "text": text})
        save(entries)
    elif option == "2":
        for i in range(len(entries)):
            show(i + 1, entries[i])
    elif option == "3":
        search(entries, input("Search: "))
    elif option == "4":
        edit(entries)
    elif option == "5":
        break
