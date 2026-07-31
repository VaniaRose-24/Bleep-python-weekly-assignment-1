# ---------------------------------------------------------
# Question 10
# Student Record Management System
# ---------------------------------------------------------

students = []


def add_student():
    try:
        name = input("Enter Student Name: ")
        roll = int(input("Enter Roll Number: "))
        marks = float(input("Enter Marks: "))

        students.append({
            "Name": name,
            "Roll": roll,
            "Marks": marks
        })

        print("Student Added Successfully!\n")

    except ValueError:
        print("Invalid Input!\n")


def display_students():

    if not students:
        print("No Student Records Found.\n")
        return

    print("\nStudent Records")

    for student in students:
        print(student)


def search_student():

    roll = int(input("Enter Roll Number: "))

    found = [student for student in students if student["Roll"] == roll]

    if found:
        print(found[0])
    else:
        print("Student Not Found")


def save_to_file():

    try:

        file = open("students.txt", "w")

        for student in students:
            file.write(str(student) + "\n")

        file.close()

        print("Records Saved Successfully.\n")

    except Exception:
        print("Error Saving File.\n")


while True:

    print("\n===== STUDENT RECORD MANAGEMENT =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Save Records")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        save_to_file()

    elif choice == "5":
        print("Program Ended.")
        break

    else:
        print("Invalid Choice!")