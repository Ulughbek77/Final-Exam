s = "domination"
for ch in s:
    if s.count(ch) >= 2:
        print(ch, s.count(ch))
        break
