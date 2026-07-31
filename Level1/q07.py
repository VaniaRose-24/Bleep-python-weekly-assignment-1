# ---------------------------------------------------------
# Question 7
# Count the number of vowels, consonants, digits, and special characters in a string.
# ---------------------------------------------------------

text = input("Enter a string: ")

vowels = 0
consonants = 0
digits = 0
special = 0

for ch in text:
    if ch.lower() in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    else:
        special += 1

print("\nCharacter Count")
print("----------------")
print("Vowels            :", vowels)
print("Consonants        :", consonants)
print("Digits            :", digits)
print("Special Characters:", special)