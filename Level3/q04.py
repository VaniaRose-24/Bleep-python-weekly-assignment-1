# ---------------------------------------------------------
# Question 4
# Reverse a string using recursion
# ---------------------------------------------------------

def reverse_string(text):

    if len(text) == 0:
        return text

    return reverse_string(text[1:]) + text[0]


string = input("Enter a string: ")

print("Reversed String:", reverse_string(string))