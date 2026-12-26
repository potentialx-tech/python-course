# Recursion: a function that calls itself
def countdown(n):
    if n == 0:
        print("Liftoff!")
        return
    print(n)
    countdown(n - 1)


countdown(3)


def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)


print("5! =", factorial(5))


def count_files(folder):
    total = 0
    for item in folder:
        if isinstance(item, list):
            total += count_files(item)
        else:
            total += 1
    return total


my_stuff = ["a.txt", ["b.jpg", "c.jpg"], [["d.py", "e.py"], "f.txt"]]
print("Files:", count_files(my_stuff))
