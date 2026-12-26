import random
import time
import turtle


class Snake:
    def __init__(self):
        self.segments = []
        for i in range(3):
            self.grow((-20 * i, 0))
        self.head = self.segments[0]

    def grow(self, position):
        segment = turtle.Turtle("square")
        segment.color("lime")
        segment.penup()
        segment.goto(position)
        self.segments.append(segment)

    def move(self):
        for i in range(len(self.segments) - 1, 0, -1):
            previous = self.segments[i - 1]
            self.segments[i].goto(previous.position())
        self.head.forward(20)

    def turn(self, heading):
        if abs(self.head.heading() - heading) != 180:
            self.head.setheading(heading)

    def hit_itself(self):
        for segment in self.segments[1:]:
            if self.head.distance(segment) < 10:
                return True
        return False


class Food(turtle.Turtle):
    def __init__(self):
        super().__init__("circle")
        self.color("red")
        self.penup()
        self.move()

    def move(self):
        x = random.randint(-13, 13) * 20
        y = random.randint(-13, 13) * 20
        self.goto(x, y)


class Scoreboard(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.points = 0
        self.hideturtle()
        self.color("white")
        self.penup()
        self.goto(0, 260)
        self.show()

    def show(self):
        self.clear()
        text = f"Score: {self.points}"
        self.write(text, align="center", font=("Arial", 20))

    def add_point(self):
        self.points += 1
        self.show()


screen = turtle.Screen()
screen.setup(600, 600)
screen.bgcolor("black")
screen.title("Snake")
screen.tracer(0)
snake = Snake()
food = Food()
scoreboard = Scoreboard()
screen.listen()
screen.onkey(lambda: snake.turn(90), "Up")
screen.onkey(lambda: snake.turn(270), "Down")
screen.onkey(lambda: snake.turn(180), "Left")
screen.onkey(lambda: snake.turn(0), "Right")
playing = True
while playing:
    screen.update()
    time.sleep(0.1)
    snake.move()

    if snake.head.distance(food) < 15:
        food.move()
        snake.grow(snake.segments[-1].position())
        scoreboard.add_point()

    x, y = snake.head.position()
    if abs(x) > 290 or abs(y) > 290 or snake.hit_itself():
        playing = False

scoreboard.goto(0, 0)
scoreboard.write("Game over", align="center", font=("Arial", 24))
print(f"Game over. Score: {scoreboard.points}")
screen.exitonclick()
