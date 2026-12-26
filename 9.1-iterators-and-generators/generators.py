# What a for loop does under the hood
colors = ["red", "green", "blue"]
iterator = iter(colors)

print(next(iterator))
print(next(iterator))
print(next(iterator))


# A generator: a function that pauses at every yield
def countdown(n):
    print("Countdown starts")
    while n > 0:
        yield n
        n -= 1
    print("Liftoff!")


for number in countdown(3):
    print(number)
