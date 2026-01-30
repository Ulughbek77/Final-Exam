l1 = ['a','b','c','d']
l2 = ['d','e','f','g','h']

print("Missing:", set(l1) - set(l2))
print("Additional:", set(l2) - set(l1))
