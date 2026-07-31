# ---------------------------------------------------------
# Question 13
# Find all factors of a number
# ---------------------------------------------------------

number = int(input("Enter a number: "))

print("Factors of", number, "are:")

for i in range(1, number + 1):
    if number % i == 0:
        print(i, end=" ")