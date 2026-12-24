# Most data types (string, number, list, etc) compare by content when you use == to compare them.

# For objects, this is not the case. The == operator checks if the two variables point to the exact same object in memory - not if their content matches.

# The __eq__() method allows you to change this behavior.

class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __eq__(self, other):
    return self.name == other.name and self.age == other.age

p1 = Person("Linus", 30)
p2 = Person("Linus", 30)

print(p1 == p2)
