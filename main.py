import json
from pathlib import Path

FILE = Path(__file__).parent / "students.json"


# Read student records
def load_students():
    if FILE.exists():
        with open(FILE, "r") as file:
            return json.load(file)
    return []


# Save student records
def save_students(students):
    with open(FILE, "w") as file:
        json.dump(students, file, indent=4)


# Add a student
def add_student():
    students = load_students()

    student_id = input("Enter Student ID: ")

    # Check duplicate ID
    for student in students:
        if student["student_id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ")

    try:
        age = int(input("Enter Student Age: "))
        if age <= 0:
            print("Age must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid age.")
        return

    branch = input("Enter Branch: ")

    student = {
        "student_id": student_id,
        "name": name,
        "age": age,
        "branch": branch
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")
# View all students
def view_students():
    students = load_students()

    if not students:
        print("No student records found.")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:
        print("Student ID:", student["student_id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Branch:", student["branch"])
        print("--------------------------")
# Search student by ID
def search_student():
    students = load_students()

    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student["student_id"] == student_id:
            print("\nStudent Found!")
            print("Student ID:", student["student_id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Branch:", student["branch"])
            return

    print("Student not found.")
# Update student details
def update_student():
    students = load_students()

    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["student_id"] == student_id:

            print("Student found!")

            name = input("Enter new name: ")

            try:
                age = int(input("Enter new age: "))
                if age <= 0:
                    print("Age must be greater than zero.")
                    return
            except ValueError:
                print("Please enter a valid age.")
                return

            branch = input("Enter new branch: ")

            student["name"] = name
            student["age"] = age
            student["branch"] = branch

            save_students(students)

            print("Student updated successfully!")
            return

    print("Student not found.")  
# Delete student
def delete_student():
    students = load_students()

    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["student_id"] == student_id:
            students.remove(student)
            save_students(students)

            print("Student deleted successfully!")
            return

    print("Student not found.")

# Display menu
def show_menu():
    print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


while True:
    show_menu()

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
       update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using the application!")
        break

    else:
        print("Invalid choice. Please try again.")