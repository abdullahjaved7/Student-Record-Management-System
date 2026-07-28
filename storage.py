# File Handling *******************************************************************************

from student import Student

import json

DATA_FILE = "data.json"


def save_data(students):

    with open(DATA_FILE, "w", encoding="utf-8") as file:

        students_data = [student.to_dict() for student in students]
        json.dump(students_data, file, indent=4)


def load_data():

    students = []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:

            loaded_data = json.load(file)

            for student_data in loaded_data:
                students.append(Student.from_dict(student_data))
            return students

    except FileNotFoundError:
        print("No saved records found. Starting with an empty database.")
        return students

    except json.JSONDecodeError:
        print("The data file is corrupted. Starting with an empty database.")
        return students
