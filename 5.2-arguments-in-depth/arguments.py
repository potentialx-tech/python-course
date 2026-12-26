# Arguments in depth
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}.")


greet("Ana")
greet("Luis", "Good morning")
greet(greeting="Hey there", name="Sofia")


def average(*numbers):
    return sum(numbers) / len(numbers)


print(average(8, 9, 10))
print(average(7, 6))


def profile(name, **details):
    print(f"Profile of {name}")
    for key, value in details.items():
        print(f"  {key}: {value}")


profile("Ana", age=28, city="Austin")
