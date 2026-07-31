# ---------------------------------------------------------
# Question 15
# Print a diamond star pattern
# ---------------------------------------------------------

rows = int(input("Enter the number of rows: "))

# Upper Half
for i in range(rows):
    print(" " * (rows - i - 1), end="")
    print("* " * (i + 1))

# Lower Half
for i in range(rows - 2, -1, -1):
    print(" " * (rows - i - 1), end="")
    print("* " * (i + 1))