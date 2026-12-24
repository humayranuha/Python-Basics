# The __str__() method is a magic method that controls what is returned when the object is printed, or passed to str().

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"{self.name} ({self.age})"
    
p1 = Person("Ela", 25)
print(p1)