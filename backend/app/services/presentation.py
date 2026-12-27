from app.schemas.api import StudentOut
from app.models.entities import StudentRecord
from decimal import Decimal


def grade_value(grade) -> float:
    return float(grade)


def is_passing(grade, threshold: float) -> bool:
    return Decimal(str(grade)) >= Decimal(str(threshold))


def to_student_out(student: StudentRecord, threshold: float) -> StudentOut:
    grade = grade_value(student.grade)
    return StudentOut(
        id=student.id,
        name=student.name,
        age=student.age,
        grade=grade,
        passed=is_passing(grade, threshold),
        created_at=student.created_at,
        updated_at=student.updated_at,
    )
