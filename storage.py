# File Handling *******************************************************************************

import json

DATA_FILE = "data.json"


def save_data(students):

    with open(DATA_FILE, "w", encoding="utf-8") as file:

        json.dump(students, file, indent=4)


def load_data(students):
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:

            loaded_students = json.load(file)
            students.extend(loaded_students)

    except FileNotFoundError:
        print("No saved records found. Starting with an empty database.")

    except json.JSONDecodeError:
        print("The data file is corrupted. Starting with an empty database.")
