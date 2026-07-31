# ---------------------------------------------------------
# Question 3
# Find the sum of digits using recursion
# ---------------------------------------------------------

def sum_of_digits(n):

    if n == 0:
        return 0

    return (n % 10) + sum_of_digits(n // 10)


number = int(input("Enter a number: "))

print("Sum of Digits =", sum_of_digits(number))