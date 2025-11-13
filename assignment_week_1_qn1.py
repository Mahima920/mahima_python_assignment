# Question 1 - Type Conversion
user_input = input("Enter a number with a decimal part: ")
decimal_value = float(user_input)
integer_value = int(decimal_value)
string_value = str(decimal_value)
print(f"Original float: {decimal_value}")
print(f"Converted to integer: {integer_value}")
print(f'Converted to string: "{string_value}"')