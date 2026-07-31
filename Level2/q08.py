# ---------------------------------------------------------
# Question 8
# Function to return the second largest element in a list
# ---------------------------------------------------------

def second_largest(numbers):

    unique_numbers = list(set(numbers))
    unique_numbers.sort()

    return unique_numbers[-2]


numbers = list(map(int, input("Enter list elements: ").split()))

print("Second Largest Element:", second_largest(numbers))