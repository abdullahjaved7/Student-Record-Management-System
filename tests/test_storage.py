import unittest
import tempfile
import json
import os
from unittest.mock import patch
from storage import save_data, load_data
from student import Student


class TestStorage(unittest.TestCase):

    def test_save_data_saves_students(self):
        students = [Student(1, "Abdullah", 20, 40), Student(3, "Salman", 24, 78)]

        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = os.path.join(temp_dir, "test_data.json")

            with patch("storage.DATA_FILE", file_path):
                save_data(students)

            with open(file_path, "r", encoding="utf-8") as file:
                loaded_data = json.load(file)

                self.assertEqual(len(loaded_data), 2)
                self.assertEqual(
                    loaded_data[0],
                    {"id": 1, "name": "Abdullah", "age": 20, "grades": 40},
                )
                self.assertEqual(
                    loaded_data[1],
                    {"id": 3, "name": "Salman", "age": 24, "grades": 78},
                )

    def test_load_data_loads_students(self):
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
                self.assertEqual(len(loaded_students), 2)
                self.assertEqual(loaded_students[0].get_name(), "Abdullah")
                self.assertEqual(loaded_students[1].get_name(), "Salman")
                self.assertIsInstance(loaded_students[0], Student)
                self.assertIsInstance(loaded_students[1], Student)

    def test_load_data_returns_empty_list_when_file_not_found(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = os.path.join(temp_dir, "missing_data.json")
            with patch("storage.DATA_FILE", file_path):
                students = load_data()

                self.assertEqual(students, [])

    def test_load_data_returns_empty_list_when_json_is_corrupted(self):
        data = "This is JSON Corrupted"
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = os.path.join(temp_dir, "corruptedJson.json")
            with patch("storage.DATA_FILE", file_path):
                with open(file_path, "w", encoding="utf-8") as file:
                    file.write(data)
                loaded_data = load_data()
                self.assertEqual(loaded_data, [])
