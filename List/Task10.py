from itertools import combinations

lst = ['orange', 'red', 'green', 'blue']
result = []

for i in range(len(lst)+1):
    result.extend(list(combinations(lst, i)))

print([list(x) for x in result])
