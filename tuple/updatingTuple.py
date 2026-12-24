# tuples are immutable, meaning you cannot change their values after they are created. However, you can convert a tuple to a list, modify the list, and then convert it back to a tuple.
fruits = ('apple', 'banana', 'cherry')
list_fruits = list(fruits)
list_fruits[0] = 'kiwi'
fruits = tuple(list_fruits)
print(fruits)

list_fruits = list(fruits)
list_fruits.append('orange')
fruits = tuple(list_fruits)
print(fruits)

tropical = ('mango',)
fruits += tropical
print(fruits)