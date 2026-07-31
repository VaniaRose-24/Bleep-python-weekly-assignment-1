# ---------------------------------------------------------
# Question 5
# Remove empty strings using list comprehension
# ---------------------------------------------------------

strings = ["Python", "", " ", "Programming", "AI", "   ", "ChatGPT"]

result = [string for string in strings if string.strip()]

print("Original List:")
print(strings)

print("\nList after removing empty strings:")
print(result)