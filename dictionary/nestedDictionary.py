child1 = {
    "name": "Emil",
    "age" : 12
}

child2 = {
    "name": "Tabitha",
    "age": 15
}

children = {
    "child1": child1,
    "child2": child2
}

print(children["child1"]["name"])

for key, obj in children.items():
    print(key)
    
    for k, v in obj.items():
        print(k, v)
        
        