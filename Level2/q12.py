# ---------------------------------------------------------
# Question 12
# Find the missing number from 1 to N
# ---------------------------------------------------------

numbers = list(map(int, input("Enter the numbers: ").split()))
N = int(input("Enter the value of N: "))

for i in range(1, N + 1):
    if i not in numbers:
        print("Missing Number:", i)
        break