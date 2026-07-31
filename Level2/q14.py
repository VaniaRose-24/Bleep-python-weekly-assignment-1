# ---------------------------------------------------------
# Question 14
# Sort a list without using sort()
# ---------------------------------------------------------

numbers = list(map(int, input("Enter list elements: ").split()))

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] > numbers[j]:
            numbers[i], numbers[j] = numbers[j], numbers[i]

print("Sorted List:")
print(numbers)