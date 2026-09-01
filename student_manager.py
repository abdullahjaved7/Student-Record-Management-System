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

    def find_student_by_id(self, student_id):
        for student in self.students:
            if student.get_id() == student_id:
                return student
        return None

    def find_students_by_name(self, student_name):
        matching_students = []

        for student in self.students:
            if student.get_name().lower() == student_name.lower():
                matching_students.append(student)

        return matching_students

    def add_student(self, name, age, grades):
        student_id = self._get_next_id()
        student = Student(student_id, name, age, grades)
        self.students.append(student)
        self._save()
        return True

    def get_all_students(self):
        return self.students.copy()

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

    # Student Statistics

    def get_total_students(self):
        return len(self.students)

    def get_passed_students(self):
        count = 0
        for student in self.students:
            if student.is_passed():
                count += 1
        return count

    def get_failed_students(self):
        return self.get_total_students() - self.get_passed_students()

    def get_average_grades(self):

        total_students = self.get_total_students()
        if total_students == 0:
            return 0

        total_grades = 0

        for student in self.students:
            total_grades += student.get_grades()

        return total_grades / total_students

    def get_top_student(self):
        top_student = None
        for student in self.students:
            if top_student is None:
                top_student = student
            elif student.get_grades() > top_student.get_grades():
                top_student = student
        return top_student

    def get_bottom_student(self):
        bottom_student = None
        for student in self.students:
            if bottom_student is None:
                bottom_student = student
            elif student.get_grades() < bottom_student.get_grades():
                bottom_student = student
        return bottom_student
