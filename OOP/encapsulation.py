# double underscore indicates private data, single underscroe indicates protected data
# private properties can be accessed with mangled name but not recommended

class Calculator:
    def __init__(self):
        self.result = 0

    def __validate(self, num):
        if not isinstance(num, (int, float)):
            return False
        return True

    def add(self, num):
        if self.__validate(num):
            self.result += num
        else:
            print("Invalid number")

calc = Calculator()
calc.add(10)
calc.add(5)
print(calc.result)


class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Age must be positive")

p1 = Person("Tobias", 25)
print(p1.get_age())

p1.set_age(26)
print(p1.get_age())


# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age

# p1 = Person("Emil", 30)

# # This is how Python mangles the name:
# print(p1._Person__age) # Not recommended!