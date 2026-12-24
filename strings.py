x = "This is a free source code"

# looping through x
for c in x:
    print(c)

# checking if "free" is in x    
print("free" in x)

# length of x
print(len(x))

# slicing string
print(x[2:5])
print(x[2:])
print(x[:10])
print(x[-5:-2])

# modify string
a = " Hello, World! "
print(a.upper())
print(a.lower())
print(a.strip())
print(a.split(","))
print(a.replace("H", "J"))

# concatenate string
p = "Humayra"
q = "Nuha"
name = p + " " + q
print(name)

p = 2
price = f"The price is {p:.2f} dollars"
print(price)