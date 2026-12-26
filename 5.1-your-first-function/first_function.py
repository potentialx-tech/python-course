# Your first function
def greet(name):
    print(f"Hello, {name}!")
    print("Great to have you here.")


greet("Ana")
greet("Luis")


def rectangle_area(width, height):
    return width * height


area = rectangle_area(3, 4)
print("Area:", area)
print("Double:", area * 2)
