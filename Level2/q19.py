# ---------------------------------------------------------
# Question 19
# Handle FileNotFoundError
# ---------------------------------------------------------

filename = input("Enter file name: ")

try:
    file = open(filename, "r")

    print("\nFile Contents:")
    print(file.read())

    file.close()

except FileNotFoundError:
    print("Error: File not found.")