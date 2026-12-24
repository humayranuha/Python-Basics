list1 = ["apple", "banana", "cherry"]
list2 = ["orange", "kiwi", "melon"]
list3 = list1 + list2
print(list3)

list4 = [1, 2, 3]
list5 = [4, 5, 6]
for x in list5:
    list4.append(x)
    
print(list4)

list4.extend(list5)
print(list4)