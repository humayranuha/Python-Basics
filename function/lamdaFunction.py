# A lambda function is a small anonymous function.

# A lambda function can take any number of arguments, but can only have one expression.

def myfunc(n):
    return lambda a : a * n

double = myfunc(2)
triple = myfunc(3)

print(double(5))
print(triple(5))

numbers = [1, 2, 3, 4, 5]

squared_numbers = list(map(lambda x: x ** 2, numbers))
print(squared_numbers)