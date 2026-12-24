dict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

for x in dict: # for x in dict.keys():
    print(x)
    
for x in dict: # for x in dict.values():
    print(dict[x])
    
for x, y in dict.items():
    print(x, y)