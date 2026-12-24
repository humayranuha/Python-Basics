# A decorator is a function that takes another function as input and returns a new function.
def my_decorator(func):
    def wrapper():
        return func().upper()
    return wrapper

@my_decorator
def say_hello():
    return "hello"

print(say_hello())