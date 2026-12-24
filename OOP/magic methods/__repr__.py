# While __str__() controls the readable, user-facing text shown when you print an object, __repr__() controls a more technical representation, meant for developers.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Person('{self.name}', {self.age})"

p1 = Person("Tobias", 25)
print(p1)

# __str__() gives a short, readable text. __repr__() gives a more technical result, that looks like the code needed to recreate the object.