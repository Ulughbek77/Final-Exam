lst = [[10,20],[40],[30,56,25],[10,20],[33],[40]]
result = []

for x in lst:
    if x not in result:
        result.append(x)

print(result)
