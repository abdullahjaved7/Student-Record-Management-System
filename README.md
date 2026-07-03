# Student Record System

A console-based **Student Record Management System** built with Python.

This project allows users to manage student records through an interactive menu-driven interface. Users can add, view, search, update, and delete student records. Student data is automatically saved and loaded using **JSON**, ensuring persistence between program sessions.

This project is part of my Python learning journey and is developed incrementally using **Git**, **GitHub**, and **Semantic Versioning**.

---

# Features

## Student Management

- Add new student records
- View all student records
- Search students by unique ID
- Update existing student records
- Delete student records
- Display the top-performing student
- Calculate average student grades

## Unique Student IDs

- Automatically generates a unique ID for every student
- Uses IDs for searching, updating, and deleting records

## JSON Data Storage

- Stores student records in a JSON file
- Automatically loads saved records on startup
- Preserves data between program sessions
- Human-readable data format using formatted JSON

## Input Validation

- Integer input validation
- Float input validation
- Grade validation (0–100)
- Prevents invalid user input using exception handling

## Error Handling

- Handles missing data files gracefully
- Detects corrupted JSON files
- Prevents operations on empty student records
- Displays user-friendly error messages

---

# Technologies Used

- Python 3
- Functions
- Modules
- Lists
- Dictionaries
- JSON
- Loops
- Match-Case Statements
- Exception Handling
- Context Managers (`with`)
- Git
- GitHub

---

# Project Structure

```text
Student_Record_System/
│
├── main.py              # Application entry point
├── students.py          # Student management operations
├── storage.py           # JSON data persistence
├── helpers.py           # Validation & utility functions
├── students.json        # Student database
├── README.md
└── .gitignore
```

---

# Requirements

- Python 3.10 or higher

---

# Installation

## Clone the Repository

```bash
git clone <repository-url>
```

## Navigate to the Project Folder

```bash
cd Student_Record_System
```

## Run the Application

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

- Initial release
- Add student records
- View student records
- Search student records
- Calculate average grades
- Display top student

## v0.2.0

- Added file persistence
- Automatic data loading
- Improved empty record handling
- Records persist between sessions

## v0.3.0

- Added unique student IDs
- Added update student functionality
- Added delete student functionality
- Added reusable input validation
- Added grade validation (0–100)
- Search operations now use student IDs

## v0.4.0

### Project Refactoring

- Refactored into multiple Python modules
- Added `students.py`
- Added `storage.py`
- Added `helpers.py`
- Adopted context managers (`with open()`)
- Improved project architecture and maintainability

## v0.5.0

### JSON Storage

- Replaced text-based storage with JSON
- Simplified save/load logic using the `json` module
- Added JSON corruption handling (`JSONDecodeError`)
- Improved data readability with formatted JSON
- Updated project documentation

---

# Roadmap

## v0.6.0

- Search students by both Name and ID
- Improve console table formatting
- Student statistics and reporting

## v0.7.0

- Refactor the project using Object-Oriented Programming (OOP)
- Create `Student` class
- Create `StudentManager` class
- Improve project architecture

## v1.0.0

- Graphical User Interface (GUI)
- Database integration
- Advanced search and filtering
- Professional desktop application

---

# Learning Outcomes

This project helped me practice:

- Python Fundamentals
- Functions
- Modular Programming
- Lists & Dictionaries
- CRUD Operations
- JSON Data Handling
- File Handling
- Exception Handling
- Input Validation
- Code Refactoring
- Project Organization
- Git & GitHub Workflow
- Semantic Versioning

---

# Future Learning Goals

As I continue learning Python, I plan to explore:

- Object-Oriented Programming (OOP)
- Databases (SQLite & PostgreSQL)
- GUI Development
- Software Design Principles
- Unit Testing
- REST APIs

---

# Author

**Abdullah Javed**

Bachelor's Student in Computer Science

Aspiring Software Developer | AI Automation Engineer

📧 **Email:** eduabdullah7@gmail.com

---

⭐ If you found this project helpful or interesting, consider giving it a **Star** on GitHub!