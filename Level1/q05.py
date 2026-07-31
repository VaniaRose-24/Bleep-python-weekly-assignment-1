# ---------------------------------------------------------
# Question 5
# Write a program to check whether a number is an Armstrong number.
# ---------------------------------------------------------

number = int(input("Enter a number: "))

original = number
num_digits = len(str(number))
sum_of_powers = 0

while number > 0:
    digit = number % 10
    sum_of_powers += digit ** num_digits
    number //= 10

if original == sum_of_powers:
    print(f"{original} is an Armstrong Number.")
else:
    print(f"{original} is NOT an Armstrong Number.")