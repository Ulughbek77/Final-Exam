
test_list1 = ["Gfg", "is", "not", "best", "and", "not", "CS"]
test_list2 = ["Its ok", "all ok", "wrong", "looks ok", "ok", "wrong", "thats ok"]
sub_str = "ok"

result = [test_list1[i] for i in range(len(test_list1)) if sub_str in test_list2[i]]
print(result)
