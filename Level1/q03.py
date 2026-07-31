# ---------------------------------------------------------
# Question 3
# Write a program to find the largest and second largest among three numbers.
# ---------------------------------------------------------

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

numbers = [num1, num2, num3]
numbers.sort(reverse=True)

print(f"\nLargest Number: {numbers[0]}")
print(f"Second Largest Number: {numbers[1]}")