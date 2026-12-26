from functools import wraps


# A function is an object: you can store it in another variable
def greet(name):
    return f"Hello, {name}"


say = greet
print(say("Amy"))


# A decorator takes a function and returns another one that wraps it
def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper


@log_calls
def add(a, b):
    return a + b


print(add(2, 3))
print(add.__name__)
