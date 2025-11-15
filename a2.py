set ={67,41,28,13}
print("Set :",set)

set.add(5)
print(set)

set1 = set
set2 = {3,54,42,75}

print("/nSet 1 :",set1)
print("Set 2 :",set2)
print("Difference")
print(set1.difference(set2))
print(set2.difference(set1))
print(set1.symmetric_difference(set2))
print(set2.symmetric_difference(set1))

