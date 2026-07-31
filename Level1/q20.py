# ---------------------------------------------------------
# Question 20
# Rotate a list to the left by K positions
# ---------------------------------------------------------

numbers = list(map(int, input("Enter list elements separated by spaces: ").split()))
k = int(input("Enter the value of K: "))

k = k % len(numbers)

rotated = numbers[k:] + numbers[:k]

print("List after left rotation:")
print(rotated)