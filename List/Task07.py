l1 = [2, 4, 7, 0, 5, 8]
l2 = [3, 3, -1, 7]

result = []
for i in range(len(l1)):
    if i < len(l2):
        result.append(l1[i] + l2[i])
    else:
        result.append(l1[i])

print(result)
