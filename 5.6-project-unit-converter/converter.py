# Unit converter
def celsius_to_fahrenheit(degrees):
    return degrees * 9 / 5 + 32


def km_to_miles(km):
    return km * 0.621371


def kg_to_pounds(kg):
    return kg * 2.20462


CONVERSIONS = {
    "1": ("Celsius", "Fahrenheit", celsius_to_fahrenheit),
    "2": ("kilometers", "miles", km_to_miles),
    "3": ("kilograms", "pounds", kg_to_pounds),
}


def show_menu():
    print("1) °C to °F  2) km to miles  3) kg to pounds  4) Quit")


def ask_number(message):
    return float(input(message))


def main():
    while True:
        show_menu()
        option = input("Option: ")
        if option == "4":
            print("Goodbye!")
            break
        if option not in CONVERSIONS:
            print("Invalid option.")
            continue
        source, target, convert = CONVERSIONS[option]
        value = ask_number(f"Amount in {source}: ")
        result = convert(value)
        print(f"{value} {source} = {result:.2f} {target}")


main()
