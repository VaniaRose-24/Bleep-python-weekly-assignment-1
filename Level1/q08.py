# ---------------------------------------------------------
# Question 8
# Check whether a string is a palindrome using slicing.
# ---------------------------------------------------------

text = input("Enter a string: ")

if text == text[::-1]:
    print(f'"{text}" is a Palindrome.')
else:
    print(f'"{text}" is NOT a Palindrome.')