# ---------------------------------------------------------
# Question 17
# Remove duplicate elements while maintaining order
# ---------------------------------------------------------

numbers = list(map(int, input("Enter list elements separated by spaces: ").split()))

unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

print("List after removing duplicates:")
print(unique)