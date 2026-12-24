fruits = ['apple', 'banana', 'cherry']
numbers = [1, 3, 2, 5, 4]

def mufunction(n):
    return abs(n - 50)

fruits.sort(reverse = True)
numbers.sort(key = mufunction)

print(fruits)
print(numbers)