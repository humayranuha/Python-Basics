name = input("Enter your name: ")

y = True

while y == True:
    x = input("Enter a number: ")
    
    try:
        x = float(x)
        print(f"{name} has entered {x}")
        y = False
    except:
        print(f"Invalid input {name}")
        
print(f"Thank you {name}")