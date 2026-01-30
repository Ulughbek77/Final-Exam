lst = [3,4,0,0,0,6,2,0,6,7,6,0]
result = [x for x in lst if x != 0] + [0]*lst.count(0)
print(result)
