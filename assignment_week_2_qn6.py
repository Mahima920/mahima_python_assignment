def largest_word(sentence):
    words = sentence.split()
    longest = words[0]
    for w in words[1:]:
        if len(w) > len(longest):
            longest = w
    return longest

print(largest_word("Python programming is awesome"))
