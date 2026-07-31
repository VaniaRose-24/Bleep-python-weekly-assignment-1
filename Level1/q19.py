# ---------------------------------------------------------
# Question 19
# Separate even and odd numbers
# ---------------------------------------------------------

numbers = list(map(int, input("Enter list elements separated by spaces: ").split()))

even = []
odd = []

for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("\nEven Numbers:", even)
print("Odd Numbers :", odd)