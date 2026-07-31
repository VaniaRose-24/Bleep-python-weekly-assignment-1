# ---------------------------------------------------------
# Question 10
# Merge two lists and remove duplicate elements
# ---------------------------------------------------------

def merge_lists(list1, list2):

    merged = []

    for item in list1 + list2:
        if item not in merged:
            merged.append(item)

    return merged


list1 = list(map(int, input("Enter first list: ").split()))
list2 = list(map(int, input("Enter second list: ").split()))

result = merge_lists(list1, list2)

print("Merged List without Duplicates:")
print(result)