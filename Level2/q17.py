# ---------------------------------------------------------
# Question 17
# Accept valid integer input
# ---------------------------------------------------------

while True:

    try:
        number = int(input("Enter an integer: "))
        print("You entered:", number)
        break

    except ValueError:
        print("Invalid input! Please enter an integer.")