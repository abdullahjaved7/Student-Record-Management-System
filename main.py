from student_manager import StudentManager
from helpers import get_integer, get_float
from ui import display_statistics, print_students

manager = StudentManager()

while True:

    print("\n--- Student Record Management System ---\n")
    print("1. Add a student.")
    print("2. Display all students.")
    print("3. Find student.")
    print("4. Delete student's record.")
    print("5. Update student's record.")
    print("6. Student Statistics.")
    print("0. Exit System.")

    choice = get_integer("\nEnter Number(0 - 6): ")
    print("-" * 30)

    match choice:
        case 1:
            student_name = input("Enter student name: ")
            student_age = get_integer("Enter student age: ")
            student_grades = get_float("Enter student grades: ")
            manager.add_student(student_name, student_age, student_grades)
            print("Student added successfully.")

        case 2:
            students = manager.get_all_students()
            print_students(students)

        case 3:
            while True:

                print("------ Search Menu ------")
                print("1. Find student by ID")
                print("2. Find students by name")
                print("0. Back.")

                choice = get_integer("Enter Number(0 - 2): ")
                print("-" * 30)

                match choice:
                    case 1:
                        student_id = get_integer("Enter student id: ")
                        student = manager.find_student_by_id(student_id)
                        if student:
                            print(student)
                        else:
                            print("Student not found.")
                    case 2:
                        student_name = input("Enter name: ")
                        students = manager.find_students_by_name(student_name)
                        print_students(students)
                    case 0:
                        break

                    case _:
                        print("Invalid option. Please try again.")

        case 4:
            student_id = get_integer("Enter student id: ")
            if manager.delete_student(student_id):
                print("Deleted!")
            else:
                print("Student not found.")

        case 5:
            student_id = get_integer("Enter student id: ")
            new_name = input("Enter new name: ")
            new_age = get_integer("Enter age: ")
            new_grades = get_float("Enter grades: ")
            if manager.update_student(student_id, new_name, new_age, new_grades):
                print("Updated Successfully!")
            else:
                print("Student not found.")

        case 6:
            display_statistics(manager)

        case 0:
            print("Thank you for using Student Record Management System.")
            break

        case _:
            print("Invalid option. Please try again.")
