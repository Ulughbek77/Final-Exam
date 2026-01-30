test_list = ["Gfg is good for learning", "Gfg is for geeks", "I love G4G"]
K = "l"

result = []
for sentence in test_list:
    for word in sentence.split():
        if word.lower().startswith(K.lower()):
            result.append(word)

print(result)
