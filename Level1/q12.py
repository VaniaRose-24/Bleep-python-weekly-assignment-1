# ---------------------------------------------------------
# Question 12
# Fibonacci sequence using loops
# ---------------------------------------------------------

n = int(input("Enter the number of terms: "))

first = 0
second = 1

print("Fibonacci Sequence:")

for i in range(n):
    print(first, end=" ")
    next_term = first + second
    first = second
    second = next_term