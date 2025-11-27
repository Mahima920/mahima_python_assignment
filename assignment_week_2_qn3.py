words = ["apple", "banana", "apple", "orange", "banana", "banana"]

freq = {}
for w in words:
    if w in freq:
        freq[w] += 1
    else:
        freq[w] = 1

duplicates = {}
for w, count in freq.items():
    if count > 1:
        duplicates[w] = count

print(duplicates)
