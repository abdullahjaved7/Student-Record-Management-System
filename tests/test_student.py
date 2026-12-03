import pytest
from student import Student


@pytest.fixture
def student():
    return Student(1, "Abdullah", 20, 40)


@pytest.mark.parametrize(
    "grade, expected",
    [
        (39, False),
        (40, True),
        (41, True),
    ],
)
def test_student_is_passed_based_on_grade(grade, expected):
    student = Student(1, "Abdullah", 20, grade)
    assert student.is_passed() == expected


def test_student_name_is_abdullah(student):
    assert student.get_name() == "Abdullah"


def test_student_id_is_1(student):
    assert student.get_id() == 1


def test_student_age_is_20(student):
    assert student.get_age() == 20


def test_student_grade_is_40(student):
    assert student.get_grades() == 40


def test_student_set_name_updates_student_name(student):
    student.set_name("Ali")
    assert student.get_name() == "Ali"


def test_student_set_name_raises_value_error_when_empty_name(student):
    with pytest.raises(ValueError):
        student.set_name(" ")


def test_student_set_age_updates_student_age(student):
    student.set_age(27)
    assert student.get_age() == 27


@pytest.mark.parametrize(
    "name, age, grades",
    [
        (" ", 21, 89),
        ("Abdullah", -1, 56),
        ("Abdullah", 10, 101),
        ("Abdullah", 101, 78),
        ("Abdullah", 20, -1),
    ],
)
def test_student_constructor_raises_value_error_when_data_is_invalid(name, age, grades):
    with pytest.raises(ValueError):
        Student(1, name, age, grades)


@pytest.mark.parametrize(
    "age",
    [
        -1,
        101,
    ],
)
def test_student_set_age_raises_value_error_when_invalid_age(student, age):
    with pytest.raises(ValueError):
        student.set_age(age)


@pytest.mark.parametrize(
    "age",
    [
        100,
        0,
    ],
)
def test_student_set_age_accepts_boundary_values(student, age):
    student.set_age(age)
    assert student.get_age() == age


def test_student_set_grades_updates_student_grades(student):
    student.set_grades(77)
    assert student.get_grades() == 77


@pytest.mark.parametrize(
    "grades",
    [
        101,
        -1,
    ],
)
def test_student_set_grades_raises_value_error_when_invalid_grades(student, grades):
    with pytest.raises(ValueError):
        student.set_grades(grades)


@pytest.mark.parametrize(
    "grades",
    [
        100,
        0,
    ],
)
def test_student_set_grades_accepts_boundary_values(student, grades):
    student.set_grades(grades)
    assert student.get_grades() == grades


def test_student_to_dict_returns_student_data_as_dictionary(student):
    assert student.to_dict() == {
        "id": 1,
        "name": "Abdullah",
        "age": 20,
        "grades": 40,
    }


def test_student_from_dict_returns_correct_student_object():
    student_data = {
        "id": 1,
        "name": "Abdullah",
        "age": 20,
        "grades": 40,
    }
    student = Student.from_dict(student_data)

    assert isinstance(student, Student)
    assert student.get_id() == 1
    assert student.get_name() == "Abdullah"
    assert student.get_age() == 20
    assert student.get_grades() == 40


def test_student_str_returns_correct_string(student):
    assert str(student) == "ID: 1\nName: Abdullah\nAge: 20\nGrades: 40"


def test_student_repr_returns_correct_string(student):
    assert repr(student) == "Student(id=1, name='Abdullah', age=20, grades=40)"
