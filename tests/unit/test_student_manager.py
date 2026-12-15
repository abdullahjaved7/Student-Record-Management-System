import pytest
from unittest.mock import patch

from student import Student
from student_manager import StudentManager


@patch("student_manager.load_data")
def test_find_student_by_id_returns_correct_student(mock_load_data):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 40),
        Student(2, "Anwaar", 23, 39),
        Student(3, "Mudassir", 22, 41),
    ]
    manager = StudentManager()
    student = manager.find_student_by_id(2)

    assert student is not None
    assert student.get_name() == "Anwaar"
    assert student.get_age() == 23
    assert student.get_grades() == 39


@patch("student_manager.load_data")
def test_find_student_by_id_returns_none_when_no_students_exist(mock_load_data):
    mock_load_data.return_value = []

    manager = StudentManager()

    assert manager.find_student_by_id(2) is None


@patch("student_manager.load_data")
def test_find_student_by_id_returns_none_when_student_not_found(mock_load_data):
    mock_load_data.return_value = [
        Student(2, "Anwaar", 23, 39),
        Student(3, "Mudassir", 22, 41),
    ]

    manager = StudentManager()

    assert manager.find_student_by_id(99) is None


@patch("student_manager.load_data")
def test_find_students_by_name_returns_correct_matching_students(mock_load_data):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 40),
        Student(2, "Anwaar", 23, 39),
        Student(4, "Abdullah", 21, 80),
    ]

    manager = StudentManager()
    students = manager.find_students_by_name("Abdullah")

    assert len(students) == 2
    assert students[0].get_id() == 1
    assert students[0].get_name() == "Abdullah"
    assert students[1].get_id() == 4
    assert students[1].get_name() == "Abdullah"


@pytest.mark.parametrize(
    "name",
    [
        "ABDULLAH",
        "aBDuLlAh",
        "abdullah",
        "Abdullah",
    ],
)
@patch("student_manager.load_data")
def test_find_students_by_name_is_case_insensitive(mock_load_data, name):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 23, 78),
        Student(2, "Salman", 24, 80),
        Student(3, "ABDULLAH", 22, 58),
    ]
    manager = StudentManager()
    students = manager.find_students_by_name(name)
    assert len(students) == 2
    assert students[0].get_id() == 1
    assert students[0].get_name() == "Abdullah"
    assert students[0].get_age() == 23
    assert students[0].get_grades() == 78
    assert students[1].get_id() == 3
    assert students[1].get_name() == "ABDULLAH"
    assert students[1].get_age() == 22
    assert students[1].get_grades() == 58


@patch("student_manager.load_data")
def test_find_students_by_name_returns_empty_list_when_students_not_found(
    mock_load_data,
):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 40),
        Student(2, "Anwaar", 23, 39),
        Student(4, "Abdullah", 21, 80),
    ]

    manager = StudentManager()

    assert manager.find_students_by_name("Salman") == []


@patch("student_manager.load_data")
def test_find_students_by_name_returns_empty_list_when_no_students_exist(
    mock_load_data,
):
    mock_load_data.return_value = []

    manager = StudentManager()

    assert manager.find_students_by_name("Mudassir") == []


@patch("student_manager.load_data")
@patch("student_manager.save_data")
def test_add_student_adds_correct_student_generates_next_id_and_returns_true(
    mock_save_data, mock_load_data
):
    mock_load_data.return_value = [
        Student(4, "Abdullah", 20, 40),
        Student(3, "Mudassir", 22, 41),
    ]

    manager = StudentManager()
    result = manager.add_student("Anwaar", 23, 78)
    students = manager.find_students_by_name("Anwaar")

    assert result is True
    assert len(students) == 1
    assert students[0].get_id() == 5
    assert students[0].get_name() == "Anwaar"
    assert students[0].get_age() == 23
    assert students[0].get_grades() == 78
    mock_save_data.assert_called_once_with(manager.students)


@patch("student_manager.load_data")
@patch("student_manager.save_data")
def test_add_student_adds_correct_student_into_empty_collection(
    mock_save_data, mock_load_data
):
    mock_load_data.return_value = []
    manager = StudentManager()
    result = manager.add_student("Ali", 27, 77)
    students = manager.find_students_by_name("Ali")
    assert result is True
    assert len(students) == 1
    assert students[0].get_id() == 1
    assert students[0].get_name() == "Ali"
    assert students[0].get_age() == 27
    assert students[0].get_grades() == 77
    mock_save_data.assert_called_once_with(manager.students)


@patch("student_manager.load_data")
@patch("student_manager.save_data")
def test_delete_student_removes_correct_student_and_returns_true(
    mock_save_data, mock_load_data
):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 40),
        Student(2, "Anwaar", 23, 39),
        Student(3, "Mudassir", 22, 41),
    ]

    manager = StudentManager()
    result = manager.delete_student(1)
    student = manager.find_student_by_id(1)

    assert result is True
    assert student is None
    mock_save_data.assert_called_once_with(manager.students)


@patch("student_manager.load_data")
@patch("student_manager.save_data")
def test_delete_student_returns_false_when_no_students_exist(
    mock_save_data, mock_load_data
):
    mock_load_data.return_value = []

    manager = StudentManager()
    result = manager.delete_student(1)

    assert result is False
    mock_save_data.assert_not_called()


@patch("student_manager.load_data")
@patch("student_manager.save_data")
def test_delete_student_returns_false_when_student_not_found(
    mock_save_data, mock_load_data
):
    mock_load_data.return_value = [
        Student(2, "Anwaar", 23, 39),
        Student(3, "Mudassir", 22, 41),
    ]

    manager = StudentManager()
    result = manager.delete_student(1)

    assert result is False
    mock_save_data.assert_not_called()


@patch("student_manager.load_data")
@patch("student_manager.save_data")
def test_update_student_updates_student_data_correctly_and_returns_true(
    mock_save_data, mock_load_data
):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 40),
        Student(2, "Anwaar", 23, 39),
        Student(3, "Mudassir", 22, 41),
    ]
    manager = StudentManager()
    result = manager.update_student(2, "Salman", 25, 78)
    student = manager.find_student_by_id(2)

    assert result is True
    assert student.get_name() == "Salman"
    assert student.get_age() == 25
    assert student.get_grades() == 78
    mock_save_data.assert_called_once_with(manager.students)


@patch("student_manager.load_data")
@patch("student_manager.save_data")
def test_update_student_returns_false_when_student_not_found(
    mock_save_data, mock_load_data
):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 40),
        Student(3, "Mudassir", 22, 41),
    ]
    manager = StudentManager()
    result = manager.update_student(2, "Salman", 25, 78)

    assert result is False
    mock_save_data.assert_not_called()


@patch("student_manager.load_data")
@patch("student_manager.save_data")
def test_update_student_returns_false_when_no_student_exist(
    mock_save_data, mock_load_data
):
    mock_load_data.return_value = []
    manager = StudentManager()
    result = manager.update_student(2, "Salman", 25, 78)

    assert result is False
    mock_save_data.assert_not_called()


@patch("student_manager.load_data")
def test_get_total_students_returns_correct_number_of_students(mock_load_data):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 40),
        Student(2, "Anwaar", 23, 39),
        Student(3, "Mudassir", 22, 41),
    ]

    manager = StudentManager()
    assert manager.get_total_students() == 3


@patch("student_manager.load_data")
def test_get_total_students_returns_zero_when_no_students(mock_load_data):
    mock_load_data.return_value = []

    manager = StudentManager()
    assert manager.get_total_students() == 0


@patch("student_manager.load_data")
def test_get_passed_students_returns_correct_total_of_passed_students(mock_load_data):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 40),
        Student(2, "Anwaar", 23, 39),
        Student(3, "Mudassir", 22, 41),
    ]

    manager = StudentManager()
    assert manager.get_passed_students() == 2


@patch("student_manager.load_data")
def test_get_passed_students_returns_zero_when_no_students(mock_load_data):
    mock_load_data.return_value = []

    manager = StudentManager()
    assert manager.get_passed_students() == 0


@patch("student_manager.load_data")
def test_get_failed_students_returns_correct_total_of_failed_students(mock_load_data):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 40),
        Student(2, "Anwaar", 23, 39),
        Student(3, "Mudassir", 22, 41),
    ]

    manager = StudentManager()
    assert manager.get_failed_students() == 1


@patch("student_manager.load_data")
def test_get_failed_students_returns_zero_when_no_students(mock_load_data):
    mock_load_data.return_value = []

    manager = StudentManager()
    assert manager.get_failed_students() == 0


@patch("student_manager.load_data")
def test_get_average_grades_returns_correct_average_grades(mock_load_data):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 45),
        Student(2, "Anwaar", 23, 65),
    ]

    manager = StudentManager()
    assert manager.get_average_grades() == 55


@patch("student_manager.load_data")
def test_get_average_grades_returns_zero_when_no_students(mock_load_data):
    mock_load_data.return_value = []

    manager = StudentManager()
    assert manager.get_average_grades() == 0


@patch("student_manager.load_data")
def test_get_top_student_returns_correct_top_student(mock_load_data):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 98),
        Student(2, "Anwaar", 23, 39),
        Student(3, "Mudassir", 22, 99),
    ]

    manager = StudentManager()
    top_student = manager.get_top_student()
    assert top_student.get_id() == 3
    assert top_student.get_name() == "Mudassir"
    assert top_student.get_age() == 22
    assert top_student.get_grades() == 99


@patch("student_manager.load_data")
def test_get_top_student_returns_first_student_when_grades_are_equal(mock_load_data):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 98),
        Student(2, "Anwaar", 23, 39),
        Student(3, "Mudassir", 22, 98),
    ]
    manager = StudentManager()
    top_student = manager.get_top_student()
    assert top_student.get_id() == 1
    assert top_student.get_name() == "Abdullah"
    assert top_student.get_age() == 20
    assert top_student.get_grades() == 98


@patch("student_manager.load_data")
def test_get_top_student_returns_none_when_no_students(mock_load_data):
    mock_load_data.return_value = []

    manager = StudentManager()
    assert manager.get_top_student() is None


@patch("student_manager.load_data")
def test_get_bottom_student_returns_correct_bottom_student(mock_load_data):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 98),
        Student(3, "Anwaar", 23, 39),
        Student(2, "Mudassir", 22, 39),
    ]

    manager = StudentManager()
    bottom_student = manager.get_bottom_student()
    assert bottom_student.get_id() == 3
    assert bottom_student.get_name() == "Anwaar"
    assert bottom_student.get_age() == 23
    assert bottom_student.get_grades() == 39


@patch("student_manager.load_data")
def test_get_bottom_student_returns_none_when_no_students(mock_load_data):
    mock_load_data.return_value = []

    manager = StudentManager()
    assert manager.get_bottom_student() is None


@patch("student_manager.load_data")
def test_get_all_students_returns_copy_of_students_list(mock_load_data):
    mock_load_data.return_value = [
        Student(1, "Abdullah", 20, 98),
        Student(3, "Anwaar", 23, 39),
        Student(2, "Mudassir", 22, 39),
    ]

    manager = StudentManager()
    students = manager.get_all_students()

    assert len(students) == 3
    assert students[0].get_id() == 1
    assert students[1].get_id() == 3
    assert students[2].get_id() == 2
    students.clear()
    assert len(manager.students) == 3
