import json
import os

FILE_NAME = "students.json"

# Load students from file
def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save students to file
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

# Add student
def add_student():
    students = load_students()

    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    department = input("Enter department: ")

    student = {
        "name": name,
        "roll": roll,
        "department": department
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")

# View students
def view_students():
    students = load_students()

    if not students:
        print("No students found.")
        return

    print("\nStudent Records:")
    for student in students:
        print("-------------------")
        print(f"Name: {student['name']}")
        print(f"Roll No: {student['roll']}")
        print(f"Department: {student['department']}")

# Delete student
def delete_student():
    students = load_students()

    roll = input("Enter roll number to delete: ")

    updated_students = [
        student for student in students
        if student["roll"] != roll
    ]

    save_students(updated_students)

    print("Student deleted successfully!")

# Main menu
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        delete_student()

    elif choice == "4":
        print("Program exited.")
        break

    else:
        print("Invalid choice.")