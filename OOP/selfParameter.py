# The self parameter is a reference to the current instance of the class.
# It is used to access properties and methods that belong to the class.

class Person:
    def __init__(self, name):
        self.name = name
        
    def greet(self):
        return f"Welcome {self.name}"
    
p1 = Person("John")
print(p1.greet())