import string

set1 = ["abcdefgh","geeksforgeeks","lmnopqrst","abc"]
set2 = ["ijklmnopqrstuvwxyz","abcdefghijklmnopqrstuvwxyz","defghijklmnopqrstuvwxyz"]

count = 0
for a in set1:
    for b in set2:
        if set(a+b) == set(string.ascii_lowercase):
            count += 1

print(count)
