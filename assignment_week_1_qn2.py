full_name = input("Enter your full name: ")
first_initial = full_name[0].upper()
space_pos = full_name.find(" ")
if space_pos != -1 and space_pos + 1 < len(full_name):
    last_initial = full_name[space_pos + 1].upper()
    initials = first_initial + "." + last_initial
else:
    initials = first_initial
print("Your initials are: " + initials)
