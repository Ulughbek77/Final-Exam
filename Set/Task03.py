from collections import defaultdict

words = ['eat','cba','tae','abc','xyz']
d = defaultdict(list)

for w in words:
    d["".join(sorted(w))].append(w)

print(list(d.values()))
