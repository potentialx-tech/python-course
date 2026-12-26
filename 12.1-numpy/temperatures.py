import numpy as np

# Daily highs for one week, in °C
week = [22, 25, 31, 28, 33, 30, 24]
print(week * 2)

temps = np.array(week)
print(temps * 2)

fahrenheit = temps * 9 / 5 + 32
print(fahrenheit)

print("Average:", round(temps.mean(), 1))
days = np.array(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
print("Hottest day:", days[temps.argmax()])

hot = temps > 28
print(hot)
print(days[hot])

# Three cities, same week
cities = np.array([
    [22, 25, 31, 28, 33, 30, 24],
    [15, 17, 16, 19, 21, 20, 18],
    [28, 29, 30, 31, 30, 29, 28],
])
print(cities.shape)
print(cities.mean(axis=1).round(1))
print(cities.max(axis=0))

# From 1 to a million
million = np.arange(1, 1_000_001)
print(million.sum())
