class Person:
    def __init__(self, name, age = 18):
        self.name = name
        self.age = age
        
p1 = Person("Emily")
p2 = Person("John", 25)

print(p1.name , p1.age, p2.age)