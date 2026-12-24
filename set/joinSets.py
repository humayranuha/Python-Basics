set1 = {1, 2, 3}
set2 = {3, 4, 5}
union_set = set1.union(set2)
# set3 = set1 | set2
print(union_set)

set3 = {1,2, 3}
set4 = {3, 4, 5}
intersection_set = set3.intersection(set4)
# set5 = set3 & set4
print(intersection_set)

set5 = set1.difference(set2)
# set6 = set1 - set2
#set1.difference_update(set2)
print(set5)

set6 = set1.symmetric_difference(set2)
# set7 = set1 ^ set2
set1.symmetric_difference_update(set2)
print(set6)