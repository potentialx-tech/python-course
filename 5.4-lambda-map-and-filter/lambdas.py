# Lambda functions, map and filter
numbers = [3, 8, 1, 6, 10, 7]

doubles = list(map(lambda n: n * 2, numbers))
evens = list(filter(lambda n: n % 2 == 0, numbers))
print("Doubles:", doubles)
print("Evens:", evens)

texts = ["4", "15", "8"]
integers = list(map(int, texts))
print("Sum:", sum(integers))

students = [("Ana", 9.5), ("Luis", 7.0), ("Sofia", 8.8)]
ranking = sorted(students, key=lambda s: s[1], reverse=True)
print("Ranking:", ranking)
best = max(students, key=lambda s: s[1])
print("Best:", best[0])
