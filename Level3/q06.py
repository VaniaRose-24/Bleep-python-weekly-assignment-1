# ---------------------------------------------------------
# Question 6
# Check palindrome using recursion
# ---------------------------------------------------------

def is_palindrome(text):

    if len(text) <= 1:
        return True

    if text[0] != text[-1]:
        return False

    return is_palindrome(text[1:-1])


string = input("Enter a string: ")

if is_palindrome(string):
    print("Palindrome")
else:
    print("Not a Palindrome")