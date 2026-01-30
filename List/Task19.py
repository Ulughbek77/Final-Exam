from itertools import combinations

lst = [1,2,3]
for i in range(1, len(lst)+1):
    for c in combinations(lst, i):
        print(list(c))
