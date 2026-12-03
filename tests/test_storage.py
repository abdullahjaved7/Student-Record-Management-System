import json
import tempfile
import os
from unittest.mock import patch
from storage import save_data, load_data
from student import Student


def test_save_data_saves_correct_json_data_to_a_file():
    students = [Student(1, "Abdullah", 20, 40), Student(3, "Salman", 24, 78)]
    with tempfile.TemporaryDirectory() as temp_dir:
        file_path = os.path.join(temp_dir, "test_data.json")
        with patch("storage.DATA_FILE", file_path):
            save_data(students)

        with open(file_path, "r", encoding="utf-8") as file:
            loaded_data = json.load(file)

        assert loaded_data == [
            {"id": 1, "name": "Abdullah", "age": 20, "grades": 40},
            {"id": 3, "name": "Salman", "age": 24, "grades": 78},
        ]


def test_load_data_returns_correct_student_objects():
    students = [
        {"id": 1, "name": "Abdullah", "age": 20, "grades": 40},
        {"id": 3, "name": "Salman", "age": 24, "grades": 78},
    ]
    with tempfile.TemporaryDirectory() as temp_dir:
        file_path = os.path.join(temp_dir, "test_data.json")
        with patch("storage.DATA_FILE", file_path):
            with open(file_path, "w", encoding="utf-8") as file:
                json.dump(students, file)

            loaded_students = load_data()
            assert len(loaded_students) == 2
            assert isinstance(loaded_students[0], Student)
            assert isinstance(loaded_students[1], Student)
            assert loaded_students[0].get_id() == 1
            assert loaded_students[0].get_name() == "Abdullah"
            assert loaded_students[0].get_age() == 20
            assert loaded_students[0].get_grades() == 40
            assert loaded_students[1].get_id() == 3
            assert loaded_students[1].get_name() == "Salman"
            assert loaded_students[1].get_age() == 24
            assert loaded_students[1].get_grades() == 78


def test_load_data_returns_empty_list_when_file_not_found():
    with tempfile.TemporaryDirectory() as temp_dir:
        file_path = os.path.join(temp_dir, "test_data.json")
        with patch("storage.DATA_FILE", file_path):

            loaded_students = load_data()
            assert loaded_students == []


def test_load_data_returns_empty_list_when_corrupted_json():
    data = "Hi, here is Corrupted JSON."
    with tempfile.TemporaryDirectory() as temp_dir:
        file_path = os.path.join(temp_dir, "test_data.json")
        with patch("storage.DATA_FILE", file_path):
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(data)

            loaded_students = load_data()
            assert loaded_students == []
