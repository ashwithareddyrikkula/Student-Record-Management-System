# Student Record Management System

## 1. Project Overview

The Student Record Management System is a Python-based application designed to manage student information efficiently.

It allows users to add, view, search, update and delete student records. Student information is stored permanently in a JSON file.

## 2. Objectives

- Manage student information.
- Store student records permanently.
- Perform CRUD operations.
- Practise Python functions and file handling.
- Handle invalid inputs and runtime errors.

## 3. Technologies Used

- Programming Language: Python
- Data Storage: JSON
- Editor: Visual Studio Code
- Python Modules: json, pathlib

## 4. Features

1. Add Student – Create a new student record.
2. View Students – Display all stored student records.
3. Search Student – Find a student using Student ID.
4. Update Student – Modify existing student details.
5. Delete Student – Remove a student record.
6. Exit – Close the application.

## 5. CRUD Operations

| Operation | Description |
|---|---|
| Create | Add new student records |
| Read | Display saved records |
| Update | Modify student information |
| Delete | Remove student records |

## 6. Project Structure

```text
StudentRecordManagementSystem/
│
├── main.py
├── students.json
├── README.md
└── .venv/
```

Note: `students.json` is generated automatically when the first student is added. `.venv` contains the project's virtual environment.

## 7. How to Run the Project

1. Install Python.
2. Open the project folder in VS Code.
3. Activate the virtual environment.
4. Run the following command:

```powershell
python main.py
```

5. Select an operation from the application menu.

## 8. Data Storage

Student information is stored in JSON format.

Each student record contains:

- Student ID
- Name
- Age
- Branch

The data remains available after the application is closed.

## 9. Expected Outcome

The application provides a simple way to manage student information through a menu-driven interface and permanent JSON storage.

## 10. Conclusion

The Student Record Management System demonstrates practical Python programming concepts, including functions, JSON file handling, exception handling and CRUD operations. It provides hands-on experience in developing a functional application.


## 11. System Architecture

The application follows a simple layered structure.

User
  |
  v
Main Menu
  |
  v
Operation Selection
  |
  +---- Add Student
  |
  +---- View Students
  |
  +---- Search Student
  |
  +---- Update Student
  |
  +---- Delete Student
  |
  v
JSON File Handling
  |
  v
students.json