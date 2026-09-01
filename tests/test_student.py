import unittest
from unittest.mock import patch
from student import Student
from student_manager import StudentManager


class TestStudent(unittest.TestCase):

    def setUp(self):
        self.student = Student(1, "Abdullah", 20, 40)

    def test_student_passes_when_grade_is_40(self):
        self.assertTrue(self.student.is_passed())

    def test_student_fails_when_grade_is_39(self):
        student = Student(2, "Ali", 21, 39)
        self.assertFalse(student.is_passed())

    def test_student_passes_when_grade_is_41(self):
        student = Student(3, "Anwaar", 21, 41)
        self.assertTrue(student.is_passed())

    def test_student_name_is_abdullah(self):
        self.assertEqual(self.student.get_name(), "Abdullah")

    def test_student_id_is_1(self):
        self.assertEqual(self.student.get_id(), 1)

    def test_student_age_is_20(self):
        self.assertEqual(self.student.get_age(), 20)

    def test_student_grades_are_40(self):
        self.assertEqual(self.student.get_grades(), 40)

    def test_student_to_dict_returns_correct_dictionary(self):
        expected = {
            "id": 1,
            "name": "Abdullah",
            "age": 20,
            "grades": 40,
        }
        self.assertEqual(self.student.to_dict(), expected)

    def test_student_set_name_updates_student_name(self):
        self.student.set_name("Ali")
        self.assertEqual(self.student.get_name(), "Ali")

    def test_set_name_raises_value_error_when_empty_name(self):
        with self.assertRaises(ValueError):
            Student(1, " ", 23, 87)

    def test_student_set_age_updates_student_age(self):
        self.student.set_age(21)
        self.assertEqual(self.student.get_age(), 21)

    def test_student_set_age_raises_value_error_when_age_is_invalid(self):
        with self.assertRaises(ValueError):
            Student(1, "Abdullah", 102, 87)

    def test_student_set_grades_updates_student_grades(self):
        self.student.set_grades(47)
        self.assertEqual(self.student.get_grades(), 47)

    def test_student_set_grades_raises_value_error_when_grades_are_invalid(self):
        with self.assertRaises(ValueError):
            Student(1, "Abdullah", 23, 101)

    @patch("student_manager.load_data")
    def test_find_student_by_id(self, mock_load_data):
        mock_load_data.return_value = [
            Student(1, "Abdullah", 20, 40),
            Student(2, "Anwaar", 23, 39),
            Student(3, "Mudassir", 22, 41),
        ]

        manager = StudentManager()
        student = manager.find_student_by_id(1)

        self.assertIsNotNone(student)
        self.assertEqual(student.get_name(), "Abdullah")

    @patch("student_manager.load_data")
    def test_find_student_by_id_return_none(self, mock_load_data):
        mock_load_data.return_value = [
            Student(1, "Abdullah", 20, 40),
            Student(2, "Anwaar", 23, 39),
            Student(3, "Mudassir", 22, 41),
        ]

        manager = StudentManager()
        student = manager.find_student_by_id(999)

        self.assertIsNone(student)

    @patch("student_manager.load_data")
    @patch("student_manager.save_data")
    def test_add_student(self, mock_save_data, mock_load_data):
        mock_load_data.return_value = []

        manager = StudentManager()
        result = manager.add_student("Omar", 25, 55)
        students = manager.find_students_by_name("Omar")

        self.assertTrue(result)
        self.assertEqual(len(students), 1)
        self.assertEqual(students[0].get_name(), "Omar")
        self.assertEqual(students[0].get_age(), 25)
        self.assertEqual(students[0].get_grades(), 55)
        mock_save_data.assert_called_once_with(manager.students)

    @patch("student_manager.load_data")
    @patch("student_manager.save_data")
    def test_add_student_generates_next_id(self, mock_save_data, mock_load_data):
        mock_load_data.return_value = [
            Student(1, "Abdullah", 20, 40),
            Student(4, "Mudassir", 24, 60),
            Student(5, "Salman", 34, 39),
        ]
        manager = StudentManager()
        manager.add_student("Orhan", 27, 90)
        student = manager.find_student_by_id(6)
        self.assertEqual(student.get_id(), 6)
        mock_save_data.assert_called_once_with(manager.students)

    @patch("student_manager.load_data")
    @patch("student_manager.save_data")
    def test_delete_student_removes_student(self, mock_save_data, mock_load_data):
        mock_load_data.return_value = [
            Student(1, "Abdullah", 20, 40),
            Student(2, "Anwaar", 23, 39),
        ]

        manager = StudentManager()
        result = manager.delete_student(1)
        student = manager.find_student_by_id(1)

        self.assertTrue(result)
        self.assertIsNone(student)
        mock_save_data.assert_called_once_with(manager.students)

    @patch("student_manager.load_data")
    @patch("student_manager.save_data")
    def test_delete_student_returns_false_when_student_not_found(
        self, mock_save_data, mock_load_data
    ):
        mock_load_data.return_value = []

        manager = StudentManager()
        result = manager.delete_student(1)

        self.assertFalse(result)
        mock_save_data.assert_not_called()

    @patch("student_manager.load_data")
    @patch("student_manager.save_data")
    def test_update_student_updates_data(self, mock_save_data, mock_load_data):
        mock_load_data.return_value = [Student(2, "Anwaar", 23, 39)]

        manager = StudentManager()
        result = manager.update_student(2, "Salman", 24, 56)
        student = manager.find_student_by_id(2)

        self.assertTrue(result)
        self.assertEqual(student.get_name(), "Salman")
        self.assertEqual(student.get_age(), 24)
        self.assertEqual(student.get_grades(), 56)
        mock_save_data.assert_called_once_with(manager.students)

    @patch("student_manager.load_data")
    @patch("student_manager.save_data")
    def test_update_student_returns_false_when_student_not_found(
        self, mock_save_data, mock_load_data
    ):
        mock_load_data.return_value = []

        manager = StudentManager()
        result = manager.update_student(2, "Salman", 24, 56)

        self.assertFalse(result)
        mock_save_data.assert_not_called()

    @patch("student_manager.load_data")
    def test_get_total_students(self, mock_load_data):
        mock_load_data.return_value = [
            Student(1, "Abdullah", 20, 40),
            Student(2, "Anwaar", 23, 39),
        ]

        manager = StudentManager()
        total_students = manager.get_total_students()

        self.assertEqual(total_students, 2)

    @patch("student_manager.load_data")
    def test_get_total_students_returns_zero_when_no_students(self, mock_load_data):
        mock_load_data.return_value = []

        manager = StudentManager()
        total_students = manager.get_total_students()

        self.assertEqual(total_students, 0)

    @patch("student_manager.load_data")
    def test_find_students_by_name(self, mock_load_data):
        mock_load_data.return_value = [
            Student(1, "Abdullah", 20, 40),
            Student(2, "Anwaar", 23, 39),
            Student(4, "Abdullah", 21, 80),
        ]

        manager = StudentManager()
        students = manager.find_students_by_name("Abdullah")

        self.assertEqual(len(students), 2)
        self.assertEqual(students[0].get_name(), "Abdullah")
        self.assertEqual(students[1].get_name(), "Abdullah")

    @patch("student_manager.load_data")
    def test_find_students_by_name_returns_empty_list_when_no_match(
        self, mock_load_data
    ):
        mock_load_data.return_value = []

        manager = StudentManager()
        students = manager.find_students_by_name("Omar")

        self.assertEqual(students, [])

    @patch("student_manager.load_data")
    def test_get_passed_students(self, mock_load_data):
        mock_load_data.return_value = [
            Student(1, "Abdullah", 20, 40),
            Student(2, "Anwaar", 23, 39),
            Student(3, "Salman", 24, 56),
            Student(4, "Mudassir", 24, 26),
        ]

        manager = StudentManager()
        passed_students = manager.get_passed_students()

        self.assertEqual(passed_students, 2)

    @patch("student_manager.load_data")
    def test_get_passed_students_returns_zero_when_no_students(self, mock_load_data):
        mock_load_data.return_value = []

        manager = StudentManager()
        passed_students = manager.get_passed_students()

        self.assertEqual(passed_students, 0)

    @patch("student_manager.load_data")
    def test_get_failed_students(self, mock_load_data):
        mock_load_data.return_value = [
            Student(1, "Abdullah", 20, 40),
            Student(2, "Anwaar", 23, 39),
            Student(3, "Salman", 24, 56),
            Student(4, "Mudassir", 24, 26),
        ]

        manager = StudentManager()
        failed_students = manager.get_failed_students()

        self.assertEqual(failed_students, 2)

    @patch("student_manager.load_data")
    def test_get_failed_students_returns_zero_when_no_students(self, mock_load_data):
        mock_load_data.return_value = []

        manager = StudentManager()
        failed_students = manager.get_failed_students()

        self.assertEqual(failed_students, 0)

    @patch("student_manager.load_data")
    def test_get_average_grades(self, mock_load_data):
        mock_load_data.return_value = [
            Student(1, "Abdullah", 20, 40),
            Student(4, "Mudassir", 24, 60),
        ]

        manager = StudentManager()
        grades = manager.get_average_grades()

        self.assertEqual(grades, 50)

    @patch("student_manager.load_data")
    def test_get_average_grades_returns_zero_when_no_students(self, mock_load_data):
        mock_load_data.return_value = []

        manager = StudentManager()
        grades = manager.get_average_grades()

        self.assertEqual(grades, 0)

    @patch("student_manager.load_data")
    def test_get_top_student(self, mock_load_data):
        mock_load_data.return_value = [
            Student(1, "Abdullah", 20, 40),
            Student(4, "Mudassir", 24, 60),
            Student(5, "Salman", 34, 60),
        ]

        manager = StudentManager()
        top_student = manager.get_top_student()

        self.assertIsNotNone(top_student)
        self.assertEqual(top_student.get_grades(), 60)
        self.assertEqual(top_student.get_name(), "Mudassir")

    @patch("student_manager.load_data")
    def test_get_top_student_returns_none_when_no_students(self, mock_load_data):
        mock_load_data.return_value = []

        manager = StudentManager()
        top_student = manager.get_top_student()

        self.assertIsNone(top_student)

    @patch("student_manager.load_data")
    def test_get_bottom_student(self, mock_load_data):
        mock_load_data.return_value = [
            Student(1, "Abdullah", 20, 40),
            Student(4, "Mudassir", 24, 60),
            Student(5, "Salman", 34, 39),
        ]

        manager = StudentManager()
        bottom_student = manager.get_bottom_student()

        self.assertIsNotNone(bottom_student)
        self.assertEqual(bottom_student.get_grades(), 39)
        self.assertEqual(bottom_student.get_name(), "Salman")

    @patch("student_manager.load_data")
    def test_get_bottom_student_returns_none_when_no_students(self, mock_load_data):
        mock_load_data.return_value = []

        manager = StudentManager()
        bottom_student = manager.get_bottom_student()

        self.assertIsNone(bottom_student)

    @patch("student_manager.load_data")
    def test_get_all_students_returns_copy(self, mock_load_data):
        mock_load_data.return_value = [
            Student(1, "Abdullah", 20, 40),
            Student(4, "Mudassir", 24, 60),
            Student(5, "Salman", 34, 39),
        ]

        manager = StudentManager()
        students = manager.get_all_students()
        students.clear()

        self.assertEqual(len(manager.students), 3)

    def test_from_dict_creates_student(self):
        data = {"id": 1, "name": "Abdullah", "age": 20, "grades": 40}

        student = Student.from_dict(data)

        self.assertEqual(student.get_id(), 1)
        self.assertEqual(student.get_name(), "Abdullah")
        self.assertEqual(student.get_age(), 20)
        self.assertEqual(student.get_grades(), 40)

    def test_str_returns_correct_string(self):
        result = str(self.student)
        self.assertEqual(result, "ID: 1\nName: Abdullah\nAge: 20\nGrades: 40")

    def test_repr_returns_correct_string(self):
        result = repr(self.student)
        self.assertEqual(result, "Student(id=1, name='Abdullah', age=20, grades=40)")
