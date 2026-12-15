from student import Student
from student_manager import StudentManager


def test_added_student_persists_after_manager_reload(temporary_storage):

    manager1 = StudentManager()
    assert manager1.get_total_students() == 0

    result = manager1.add_student("Abdullah", 21, 99)
    assert result is True
    assert temporary_storage.exists()
    assert manager1.get_total_students() == 1

    manager2 = StudentManager()
    assert manager2.get_total_students() == 1

    student = manager2.find_student_by_id(1)

    assert isinstance(student, Student)
    assert student.get_id() == 1
    assert student.get_name() == "Abdullah"
    assert student.get_age() == 21
    assert student.get_grades() == 99


def test_updated_student_persists_after_manager_reload(temporary_storage):

    manager1 = StudentManager()
    assert manager1.get_total_students() == 0

    result = manager1.add_student("Abdullah", 21, 89)
    assert temporary_storage.exists()
    assert result is True
    assert manager1.get_total_students() == 1

    is_updated = manager1.update_student(1, "Salman", 24, 87)
    assert is_updated is True

    manager2 = StudentManager()
    assert temporary_storage.exists()
    assert manager2.get_total_students() == 1

    student = manager2.find_student_by_id(1)

    assert isinstance(student, Student)
    assert student.get_id() == 1
    assert student.get_name() == "Salman"
    assert student.get_age() == 24
    assert student.get_grades() == 87


def test_deleting_last_student_leaves_empty_collection_after_reload(temporary_storage):

    manager1 = StudentManager()
    assert manager1.get_total_students() == 0

    result = manager1.add_student("Abdullah", 21, 89)
    assert temporary_storage.exists()
    assert result is True
    assert manager1.get_total_students() == 1

    is_deleted = manager1.delete_student(1)
    assert is_deleted is True

    manager2 = StudentManager()
    assert temporary_storage.exists()
    assert manager2.get_total_students() == 0

    student = manager2.find_student_by_id(1)

    assert student is None


def test_deleting_student_preserves_other_students_after_reload(temporary_storage):

    manager1 = StudentManager()
    assert manager1.get_total_students() == 0

    result1 = manager1.add_student("Abdullah", 21, 89)
    assert result1 is True
    result2 = manager1.add_student("Salman", 24, 87)
    assert result2 is True
    assert temporary_storage.exists()
    assert manager1.get_total_students() == 2

    is_deleted = manager1.delete_student(1)
    assert is_deleted is True

    manager2 = StudentManager()
    assert temporary_storage.exists()
    assert manager2.get_total_students() == 1

    student1 = manager2.find_student_by_id(1)
    assert student1 is None

    student2 = manager2.find_student_by_id(2)
    assert isinstance(student2, Student)
    assert student2.get_id() == 2
    assert student2.get_name() == "Salman"
    assert student2.get_age() == 24
    assert student2.get_grades() == 87
