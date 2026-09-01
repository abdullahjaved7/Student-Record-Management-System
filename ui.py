def print_students(students):
    if students:
        for student in students:
            print(student)
            print("-" * 30)
    else:
        print("No student records available.")


def display_statistics(manager):
    print("\n------ Student Statistics ------")
    if manager.get_total_students() > 0:
        print(f"\nTotal students: {manager.get_total_students()}")
        print(f"Passed students: {manager.get_passed_students()}")
        print(f"Failed students: {manager.get_failed_students()}")
        print(f"\nAverage Grades: {manager.get_average_grades():.2f}")
        print("\nTop Student")
        print("-" * 10)
        print(manager.get_top_student())
        print("\nBottom Student")
        print("-" * 10)
        print(manager.get_bottom_student())
    else:
        print("No student records available.")
