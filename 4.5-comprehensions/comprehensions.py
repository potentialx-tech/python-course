# Squares from 1 to 5, with a regular for loop
squares = []
for n in range(1, 6):
    squares.append(n * n)
print(squares)

# The same thing, in a single line
squares = [n * n for n in range(1, 6)]
print(squares)

# With a filter: only the even numbers
evens = [n for n in range(1, 11) if n % 2 == 0]
print(evens)

# Clean up names that came in badly typed
names = ["  anna ", "MIKE", "sophie  "]
clean = [name.strip().title() for name in names]
print(clean)

# A dictionary: each name with its number of letters
letters = {name: len(name) for name in clean}
print(letters)
