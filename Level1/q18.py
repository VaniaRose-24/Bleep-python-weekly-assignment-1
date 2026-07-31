# ---------------------------------------------------------
# Question 18
# Find the second largest and second smallest element
# ---------------------------------------------------------

numbers = list(map(int, input("Enter list elements separated by spaces: ").split()))

numbers = sorted(set(numbers))

print("Second Smallest:", numbers[1])
print("Second Largest :", numbers[-2])