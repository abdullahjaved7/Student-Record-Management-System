import unittest
from student import Student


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
