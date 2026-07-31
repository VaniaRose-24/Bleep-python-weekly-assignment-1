# ---------------------------------------------------------
# Question 11
# Find common elements between two lists
# without using sets
# ---------------------------------------------------------

list1 = list(map(int, input("Enter first list: ").split()))
list2 = list(map(int, input("Enter second list: ").split()))

common = []

for item in list1:
    if item in list2 and item not in common:
        common.append(item)

print("Common Elements:")
print(common)