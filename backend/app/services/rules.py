import math

from student import Student

from app.services.presentation import is_passing


def validate_student_fields(name: str, age: int, grade: float) -> None:
    if isinstance(age, bool) or not isinstance(age, int):
        raise ValueError("Age must be between 0 - 100")
    if isinstance(grade, bool) or not isinstance(grade, (int, float)) or not math.isfinite(grade):
        raise ValueError("Grades must be between 0 - 100")
    if len(name) > 200:
        raise ValueError("Name must be 200 characters or fewer.")
    Student(0, name, age, grade)


def build_insights(
    total: int,
    passed: int,
    failed: int,
    average: float,
    highest: float | None,
    lowest: float | None,
    threshold: float,
) -> list[str]:
    if total == 0:
        return ["No students have been registered yet."]

    insights = [
        f"{passed} of {total} students are at or above the pass mark of {threshold:g}.",
        f"{failed} of {total} students are below the pass mark.",
    ]
    if average >= threshold:
        insights.append(
            f"The average grade is {average:.2f}, which is {average - threshold:.2f} above the pass mark."
        )
    else:
        insights.append(
            f"The average grade is {average:.2f}, which is {threshold - average:.2f} below the pass mark."
        )
    if highest is not None and lowest is not None:
        insights.append(f"Grades span {highest - lowest:.2f} points, from {lowest:.2f} to {highest:.2f}.")
    return insights


def performance_label(grade: float, threshold: float) -> str:
    return "passed" if is_passing(grade, threshold) else "failed"
