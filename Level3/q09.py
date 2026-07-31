# ---------------------------------------------------------
# Question 9
# Flatten a nested list using recursion
# ---------------------------------------------------------

def flatten(lst):

    result = []

    for item in lst:

        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)

    return result


nested_list = [1, [2, [3, 4], 5], [6, 7], 8]

print("Original List:")
print(nested_list)

print("\nFlattened List:")
print(flatten(nested_list))