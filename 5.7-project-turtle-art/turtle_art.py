# Turtle art
import turtle

screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.pensize(2)
t.color("white")


def move(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()


def polygon(sides, length):
    for _ in range(sides):
        t.forward(length)
        t.left(360 / sides)


def flower(petals, length):
    colors = ["tomato", "gold", "turquoise", "orchid"]
    for i in range(petals):
        t.color(colors[i % len(colors)])
        polygon(4, length)
        t.left(360 / petals)


x = -300
for sides, length in [(3, 80), (4, 80), (6, 50), (36, 8)]:
    move(x, 150)
    polygon(sides, length)
    x += 170

move(0, -130)
flower(36, 100)
t.hideturtle()
print("Drawing done. Close the window to exit.")

turtle.done()
