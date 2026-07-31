# ---------------------------------------------------------
# Question 3
# Convert a list of strings into uppercase
# ---------------------------------------------------------

words = input("Enter words separated by spaces: ").split()

uppercase_words = [word.upper() for word in words]

print("Uppercase List:")
print(uppercase_words)