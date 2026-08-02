# 🎓 Student Record Management System

A console-based **Student Record Management System** built with **Python** following **Object-Oriented Programming (OOP)** principles.

The application allows users to manage student records, automatically stores data in JSON format, and demonstrates clean software architecture with proper separation of concerns.

---

# ✨ Features

## Student Management

- ➕ Add a student
- 📋 Display all students
- 🔍 Find a student by ID
- 🔍 Find students by Name (case-insensitive)
- ✏️ Update student records
- 🗑️ Delete student records

## Statistics Dashboard

- 📊 Total number of students
- ✅ Passed students
- ❌ Failed students
- 📈 Average grades
- 🏆 Top-performing student
- 📉 Lowest-performing student

## Data Persistence

- 💾 Automatic JSON data storage
- 📂 Automatic loading on application startup
- 🔄 Automatic saving after every modification

---

# 🛠 Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- File Handling
- Modular Programming

---

# 📁 Project Structure

```
Student_Record_System/
│
├── main.py                 # Application entry point
├── student.py              # Student class
├── student_manager.py      # Business logic
├── storage.py              # JSON file handling
├── helpers.py              # Input validation helpers
├── ui.py                   # User interface functions
├── data.json               # Student database
└── README.md
```

---

# 🏗 Project Architecture

```
User
 │
 ▼
main.py
 │
 ▼
ui.py
 │
 ▼
StudentManager
 │
 ▼
Student
 │
 ▼
storage.py
 │
 ▼
data.json
```

---

# 📚 OOP Concepts Implemented

- Classes & Objects
- Constructors
- Encapsulation
- Getters & Setters
- Class Methods
- Object Serialization
- Object Deserialization
- Composition

---

# 🧠 Software Engineering Concepts

- Separation of Concerns (SoC)
- Single Responsibility Principle (SRP)
- Command–Query Separation (CQS)
- Modular Programming
- Refactoring
- Clean Code Practices
- Reusable Components
- Layered Architecture

---

# 🚀 How to Run

1. Clone the repository

```bash
git clone <repository-url>
```

2. Navigate to the project directory

```bash
cd Student_Record_System
```

3. Run the application

```bash
python main.py
```

---

# 📈 Learning Outcomes

This project helped me practice and understand:

- Python Fundamentals
- Object-Oriented Programming
- File Handling
- JSON Serialization
- Software Architecture
- API Design
- Refactoring
- Clean Code Principles
- Git & GitHub Workflow

---

# 🎯 Future Improvements

- Unit Testing
- Logging
- Type Hints
- Sorting Students
- Filtering Students
- Partial Name Search
- SQLite Database
- Graphical User Interface (GUI)

---

# 📄 License

This project is created for learning purposes and portfolio development.

# Author

**Abdullah Javed**

Bachelor's Student in Electronics Engineering integrated with Computer Science

Aspiring Software Engineer | AI Automation Engineer

📧 **Email:** [eduabdullah7@gmail.com](mailto:eduabdullah7@gmail.com)

---

⭐ If you found this project interesting, consider giving it a star on GitHub!
