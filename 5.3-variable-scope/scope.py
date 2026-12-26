# Variable scope
FLAVOR = "with milk"


def make_coffee():
    cups = 2
    print(f"Making {cups} cups of coffee {FLAVOR}.")


make_coffee()

points = 0


def win(current, prize):
    return current + prize


points = win(points, 10)
points = win(points, 5)
print("Points:", points)
