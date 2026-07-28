from storage import load_data, save_data
from student import Student


class StudentManager:

    def __init__(self):
        self.students = load_data()

    def _save(self):
        save_data(self.students)

    def _get_next_id(self):
        max_id = 0
        for student in self.students:
            if student.get_id() > max_id:
                max_id = student.get_id()
        return max_id + 1

    def add_student(self, name, age, grades):
        student_id = self._get_next_id()
        student = Student(student_id, name, age, grades)
        self.students.append(student)
        self._save()

    def get_all_students(self):
        return self.students.copy()

    def find_student_by_id(self, student_id):
        for student in self.students:
            if student.get_id() == student_id:
                return student
        return None

    def delete_student(self, student_id):
        student = self.find_student_by_id(student_id)
        if student:
            self.students.remove(student)
            self._save()
            return True
        else:
            return False

    def update_student(self, student_id, new_name, new_age, new_grades):
        student = self.find_student_by_id(student_id)
        if student:
            student.set_name(new_name)
            student.set_age(new_age)
            student.set_grades(new_grades)
            self._save()
            return True
        else:
            return False
