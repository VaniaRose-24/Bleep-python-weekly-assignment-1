# ---------------------------------------------------------
# Question 16
# Find the largest, smallest, and average value in a list
# ---------------------------------------------------------

numbers = list(map(int, input("Enter the list elements separated by spaces: ").split()))

largest = max(numbers)
smallest = min(numbers)
average = sum(numbers) / len(numbers)

print("\nLargest Number :", largest)
print("Smallest Number:", smallest)
print("Average        :", average)