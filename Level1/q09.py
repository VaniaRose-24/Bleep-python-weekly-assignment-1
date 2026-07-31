# ---------------------------------------------------------
# Question 9
# Find the frequency of each character in a string.
# ---------------------------------------------------------

text = input("Enter a string: ")

frequency = {}

for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print("\nCharacter Frequencies:")
for char in frequency:
    print(f"{char} : {frequency[char]}")