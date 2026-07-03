# Student Record System

A console-based **Student Record Management System** built with Python.

This project allows users to manage student records through an interactive menu-driven interface. Users can add, view, search, update, and delete student records. All records are automatically saved and loaded between program sessions.

This project was built as part of my Python learning journey and follows a version-based development approach using Git and GitHub.

---

# Features

## Student Management

* Add new student records
* View all student records
* Search students by unique ID
* Update existing student records
* Delete student records
* Display the top-performing student
* Calculate average student grades

## Unique Student IDs

* Automatically generates a unique ID for every student
* Uses IDs for searching, updating, and deleting records

## Data Persistence

* Save records to a local file
* Automatically load saved records when the application starts
* Preserve data between program sessions

## Input Validation

* Integer input validation
* Float input validation
* Grade validation (0–100)
* Prevents invalid user input using exception handling

## Error Handling

* Handles missing data files gracefully
* Prevents operations on empty student records
* Provides clear error messages for invalid input

---

# Technologies Used

* Python 3
* Functions
* Modules
* Lists
* Dictionaries
* Loops
* Match-Case Statements
* File Handling
* Exception Handling
* Git
* GitHub

---

# Project Structure

```text
Student_Record_System/
│
├── main.py          # Application entry point
├── students.py      # Student management functions
├── storage.py       # File save/load operations
├── helpers.py       # Helper & validation functions
├── record.txt       # Student data
├── README.md
└── .gitignore
```

---

# Requirements

* Python 3.10 or higher

---

# Installation

## Clone the repository

```bash
git clone <repository-url>
```

## Navigate into the project

```bash
cd Student_Record_System
```

## Run the application

```bash
python main.py
```

---

# Example Menu

```text
--- Student Record Management ---

1. Add Student Record
2. View All Student Records
3. Search Student Record
4. Show Top Student
5. Show Average Grades
6. Delete Student Record
7. Update Student Record
0. Exit System
```

---

# Version History

## v0.1.0

* Add student records
* View student records
* Search student records
* Calculate average grades
* Display top student

## v0.2.0

* Added file persistence
* Added automatic data loading
* Improved empty record handling
* Improved top student calculation
* Records now persist between sessions

## v0.3.0

* Added unique student IDs
* Added update student functionality
* Added delete student functionality
* Added reusable input validation helpers
* Added grade validation (0–100)
* Updated file storage format to include IDs
* Search operations now use student IDs

## v0.4.0

### Refactoring & Code Organization

* Split the project into multiple Python modules
* Created `students.py` for student operations
* Created `storage.py` for file handling
* Created `helpers.py` for validation and utility functions
* Adopted `with open()` for safer file handling
* Improved project architecture
* Improved readability and maintainability

---

# Roadmap

## v0.5.0

* Store data using JSON
* Search students by both Name and ID
* Improve console table formatting
* Student statistics and reporting

## v0.6.0

* Object-Oriented Programming (OOP)
* Student class
* Record Manager class
* Cleaner application architecture

## v1.0.0

* Graphical User Interface (GUI)
* Database integration
* Advanced search and filtering
* Professional desktop application

---

# Learning Outcomes

This project helped me practice:

* Python Fundamentals
* Functions
* Modular Programming
* Lists & Dictionaries
* CRUD Operations
* File Handling
* Exception Handling
* Input Validation
* Code Refactoring
* Project Organization
* Git Workflow
* GitHub Workflow
* Semantic Versioning

---

# Future Goals

This project will continue to evolve as I learn more Python concepts, including:

* JSON
* Object-Oriented Programming (OOP)
* Databases
* GUI Development
* Software Design Principles

---

# Author

**Abdullah Javed**

Bachelor's Student in Computer Science

Aspiring Software Developer | AI Automation Engineer

📧 **Email:** [eduabdullah7@gmail.com](mailto:eduabdullah7@gmail.com)

---

⭐ If you found this project interesting, consider giving it a star on GitHub!
