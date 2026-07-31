# ---------------------------------------------------------
# Question 13
# Find frequency of every element
# ---------------------------------------------------------

numbers = list(map(int, input("Enter list elements: ").split()))

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print("Frequency of Elements:")

for key, value in frequency.items():
    print(key, ":", value)