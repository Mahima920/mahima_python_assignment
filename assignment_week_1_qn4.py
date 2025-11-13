password = input("Please Enter your password: ")
length = len(password)
has_letter = False
has_digit = False
has_special = False
only_letters = True
special_chars = "@#$%&"
for ch in password:
    if ('a' <= ch <= 'z') or ('A' <= ch <= 'Z'):
        has_letter = True
    elif '0' <= ch <= '9':
        has_digit = True
        only_letters = False
    elif ch in special_chars:
        has_special = True
        only_letters = False
    else:
        only_letters = False
if length < 6 or only_letters:
    print("Password strength: Weak")
elif length >= 8 and has_letter and has_digit and has_special:
    print("Password strength: Strong")
elif length >= 6 and has_letter and has_digit:
    print("Password strength: Moderate")
else:
    print("Password strength: Weak")
