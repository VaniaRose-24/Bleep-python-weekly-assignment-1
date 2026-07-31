# ---------------------------------------------------------
# Question 1
# Write a program to input marks in five subjects and calculate the total, percentage, and grade.
# ---------------------------------------------------------

marks = []

print("Enter marks for five subjects:")

for i in range(5):
    mark = float(input(f"Subject {i + 1}: "))
    marks.append(mark)

total = sum(marks)
percentage = total / 5

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

print("\n----- Result -----")
print(f"Total Marks : {total}")
print(f"Percentage  : {percentage:.2f}%")
print(f"Grade       : {grade}")