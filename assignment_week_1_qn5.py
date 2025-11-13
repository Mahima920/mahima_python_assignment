text = input("Please enter a string: ")
lower_text = ""
for ch in text:
    if 'A' <= ch <= 'Z':
        offset = ord(ch) - ord('A')
        lower_ch = chr(ord('a') + offset)
        lower_text = lower_text + lower_ch
    else:
        lower_text = lower_text + ch
freq = {}
order = []  
for ch in lower_text:
    if ch not in freq:
        freq[ch] = 1
        order.append(ch)
    else:
        freq[ch] = freq[ch] + 1
for ch in order:
    print(ch, "→", freq[ch])
