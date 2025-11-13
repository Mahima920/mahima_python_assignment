text = input("Enter a string: ")
vowel_count = 0
consonant_count = 0

vowels = "aeiouAEIOU"
for ch in text:
    if ('a' <= ch <= 'z') or ('A' <= ch <= 'Z'):
        if ch in vowels:
            vowel_count = vowel_count + 1
        else:
            consonant_count = consonant_count + 1
print("Vowels:", vowel_count)
print("Consonants:", consonant_count)
