def myfunc1(*args): # convert the undefined number of arguments into a tuple
    for num in args:
        print(num)
        
def myfunc2(**kwargs): # convert the undefined number of keyword arguments into a dictionary
    for key, value in kwargs.items():
        print(key, ":", value)
        
myfunc1(1, 2, 3, 4, 5)
myfunc2(name = "John", age = 25, city = "New York")