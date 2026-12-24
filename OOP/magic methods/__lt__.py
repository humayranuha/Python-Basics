class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def __lt__(self, other):
        return self.age < other.age
    
p1 = Person("Emily", 25)
p2 = Person("John", 23)
print(p1 < p2)