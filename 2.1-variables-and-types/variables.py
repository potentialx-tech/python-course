# Each name is a label attached to a value
age = 30
price = 19.99
name = "Emma"
is_student = True

print(type(age))
print(type(price))
print(type(name))
print(type(is_student))

# Reassigning: the label moves to another value
age = 31
print(age)

# The same label can point to another type
age = "thirty-one"
print(age, type(age))
