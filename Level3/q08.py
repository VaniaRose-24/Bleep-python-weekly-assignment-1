# ---------------------------------------------------------
# Question 8
# Read numbers until 'stop' is entered
# Calculate minimum, maximum, average and median
# ---------------------------------------------------------

numbers = []

while True:

    value = input("Enter a number (or type 'stop' to finish): ")

    if value.lower() == "stop":
        break

    try:
        numbers.append(float(value))

    except ValueError:
        print("Invalid input! Please enter a valid number.")

if len(numbers) == 0:
    print("No numbers entered.")

else:
    numbers.sort()

    minimum = numbers[0]
    maximum = numbers[-1]
    average = sum(numbers) / len(numbers)

    n = len(numbers)

    if n % 2 == 0:
        median = (numbers[n // 2 - 1] + numbers[n // 2]) / 2
    else:
        median = numbers[n // 2]

    print("\nMinimum :", minimum)
    print("Maximum :", maximum)
    print("Average :", average)
    print("Median  :", median)