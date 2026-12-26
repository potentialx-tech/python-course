# a color in RGB: red, green and blue, from 0 to 255
orange = (255, 165, 0)
print(orange)
print(orange[0])
print(len(orange))

# unpacking: one name for each value
red, green, blue = orange
print(f"red {red}, green {green}, blue {blue}")

# swap two variables
a = 1
b = 2
a, b = b, a
print(a, b)

# the one-value tuple trap
single = (5)
print(type(single))
single = (5,)
print(type(single))
