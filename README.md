# Student Record System

A console-based **Student Record Management System** built with Python using **Object-Oriented Programming (OOP)** principles.

This project allows users to manage student records through an interactive menu-driven interface. Users can add, view, search, update, and delete student records. All records are automatically saved and loaded using JSON, ensuring data persists between program sessions.

The project was built as part of my Python learning journey and follows a version-based development approach using Git and GitHub while gradually applying professional software engineering practices.

---

# Features

## Student Management

* Add new student records
* View all student records
* Search students by unique ID
* Update existing student records
* Delete student records

## Automatic Student IDs

* Automatically generates a unique ID for every student
* Prevents duplicate IDs
* Uses IDs for searching, updating, and deleting records

## JSON Data Persistence

* Stores student records in `data.json`
* Automatically loads records when the application starts
* Automatically saves changes after every add, update, or delete operation

## Input Validation

* Integer input validation
* Float input validation
* Grade validation (0–100)
* Prevents invalid user input using exception handling

## Error Handling

* Handles missing data files gracefully
* Handles corrupted JSON files
* Provides clear messages for invalid operations

## Object-Oriented Design

* Encapsulation using private attributes
* Getters and setters
* Class methods
* Object serialization (`to_dict()` / `from_dict()`)
* Clear separation of responsibilities between classes

---

# Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* Classes & Objects
* Encapsulation
* Class Methods
* JSON
* Lists
* File Handling
* Exception Handling
* Modular Programming
* Git
* GitHub

---

# Project Structure

```text
Student_Record_System/
│
├── main.py               # User interface and application entry point
├── student.py            # Student class
├── student_manager.py    # Business logic
├── storage.py            # JSON persistence
├── helpers.py            # Input validation helpers
├── data.json             # Student database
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
--- Student Record Management System ---

1. Add a student
2. Display all students
3. Find a student
4. Delete student's record
5. Update student's record
0. Exit System
```

---

# Project Architecture

```text
User
 │
 ▼
main.py
 │
 ▼
StudentManager
 │
 ├── Student Objects
 │
 └── storage.py
       │
       ▼
    data.json
```

This architecture follows the principle of **Separation of Concerns**, where each module has a single responsibility:

* **main.py** handles user interaction.
* **StudentManager** manages business logic.
* **Student** represents the student entity.
* **storage.py** handles data persistence.
* **helpers.py** provides reusable validation functions.

---

# Version History

## v0.1.0

* Basic Student Record System
* Add, View, Search students
* Average grades
* Top-performing student

## v0.2.0

* File persistence
* Automatic loading of records
* Improved error handling

## v0.3.0

* Unique Student IDs
* Update student records
* Delete student records
* Input validation
* Search by Student ID

## v0.4.0

### Project Refactoring

* Modular project structure
* Separate modules for storage, helpers, and student operations
* Improved maintainability
* Cleaner architecture

## v0.5.0

### JSON Data Storage

* Replaced text-based storage with JSON
* Implemented JSON serialization
* Added `to_dict()` and `from_dict()`
* Improved reliability of data persistence

## v0.6.0

### Object-Oriented Architecture

* Refactored the project into a fully Object-Oriented design
* Introduced the `Student` class
* Introduced the `StudentManager` class
* Implemented encapsulation using private attributes
* Added getters and setters
* Automatic ID generation handled by `StudentManager`
* Improved separation of concerns
* Refactored `main.py` into a lightweight controller
* Automatic saving after add, update, and delete operations
* Cleaner, more maintainable project architecture

---

# Learning Outcomes

This project helped me strengthen my understanding of:

* Python Fundamentals
* Object-Oriented Programming (OOP)
* Classes & Objects
* Constructors
* Encapsulation
* Getters & Setters
* Class Methods
* JSON Serialization
* Modular Programming
* Separation of Concerns
* Single Responsibility Principle (SRP)
* Command–Query Separation (CQS)
* File Handling
* Exception Handling
* Git Workflow
* GitHub Workflow
* Semantic Versioning

---

# Future Roadmap

## v0.7.0

* Student statistics
* Search by name
* Sorting and filtering
* Improved console formatting

## v0.8.0

* Unit testing with `unittest`
* Logging
* Better exception handling
* Configuration management

## v1.0.0

* Graphical User Interface (GUI)
* Database integration (SQLite)
* Advanced search and filtering
* Professional desktop application

---

# Author

**Muhammad Abdullah**

Bachelor's Student in Electronics Engineering integrated with Computer Science

Aspiring Software Engineer | AI Automation Engineer

📧 **Email:** [eduabdullah7@gmail.com](mailto:eduabdullah7@gmail.com)

---

⭐ If you found this project interesting, consider giving it a star on GitHub!
