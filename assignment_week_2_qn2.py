text = input("Enter a sentence: ")

words = text.split()
new_words = []

for i, w in enumerate(words):
    if i % 2 == 1:
        new_words.append(w[::-1])
    else:
        new_words.append(w)

result = " ".join(new_words)
print(result)
