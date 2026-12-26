import time
import turtle


class Paddle(turtle.Turtle):
    def __init__(self, x):
        super().__init__("square")
        self.color("white")
        self.shapesize(5, 1)
        self.penup()
        self.goto(x, 0)

    def up(self):
        if self.ycor() < 240:
            self.sety(self.ycor() + 20)

    def down(self):
        if self.ycor() > -240:
            self.sety(self.ycor() - 20)


class Ball(turtle.Turtle):
    def __init__(self):
        super().__init__("circle")
        self.color("white")
        self.penup()
        self.dx = 3
        self.dy = 2

    def move(self):
        self.goto(self.xcor() + self.dx, self.ycor() + self.dy)
        if abs(self.ycor()) > 290:
            self.dy = -self.dy

    def touches(self, paddle):
        close_x = abs(self.xcor() - paddle.xcor()) < 20
        close_y = abs(self.ycor() - paddle.ycor()) < 60
        return close_x and close_y

    def reset(self):
        self.goto(0, 0)
        self.dx = -self.dx


class Scoreboard(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.left = 0
        self.right = 0
        self.hideturtle()
        self.color("white")
        self.penup()
        self.goto(0, 250)
        self.show()

    def show(self):
        self.clear()
        text = f"{self.left}    {self.right}"
        self.write(text, align="center", font=("Courier", 32))

    def score(self, side):
        if side == "left":
            self.left += 1
        else:
            self.right += 1
        self.show()

    def has_winner(self):
        return self.left == 3 or self.right == 3


screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)

left = Paddle(-350)
right = Paddle(350)
ball = Ball()
scoreboard = Scoreboard()
screen.listen()
screen.onkeypress(left.up, "w")
screen.onkeypress(left.down, "s")
screen.onkeypress(right.up, "Up")
screen.onkeypress(right.down, "Down")

while not scoreboard.has_winner():
    screen.update()
    time.sleep(0.01)
    ball.move()

    if ball.dx > 0 and ball.touches(right):
        ball.dx = -ball.dx
    if ball.dx < 0 and ball.touches(left):
        ball.dx = -ball.dx

    if ball.xcor() > 390:
        scoreboard.score("left")
        ball.reset()
    if ball.xcor() < -390:
        scoreboard.score("right")
        ball.reset()

print(f"Final: {scoreboard.left} to {scoreboard.right}")
screen.exitonclick()
