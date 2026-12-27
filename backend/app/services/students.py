import csv
import io
from math import ceil

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.models.entities import StudentRecord
from app.schemas.api import ImportIssue, ImportResult, StudentOut, StudentPage
from app.services.audit import get_passing_grade, record_audit
from app.services.presentation import grade_value, to_student_out
from app.services.rules import validate_student_fields

SORTS = {
    "id": StudentRecord.id,
    "name": StudentRecord.name,
    "age": StudentRecord.age,
    "grade": StudentRecord.grade,
}


def next_student_id(db: Session) -> int:
    current = db.scalar(select(func.max(StudentRecord.id)))
    return int(current or 0) + 1


def _conditions(search: str | None, name_contains: str | None, status: str | None, threshold: float):
    conditions = []
    if search and search.strip():
        term = search.strip()
        if term.isdigit():
            conditions.append(
                or_(StudentRecord.id == int(term), func.lower(StudentRecord.name) == term.lower())
            )
        else:
            conditions.append(func.lower(StudentRecord.name) == term.lower())
    if name_contains and name_contains.strip():
        escaped = (
            name_contains.strip().replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
        )
        conditions.append(StudentRecord.name.ilike(f"%{escaped}%", escape="\\"))
    if status == "passed":
        conditions.append(StudentRecord.grade >= threshold)
    elif status == "failed":
        conditions.append(StudentRecord.grade < threshold)
    elif status not in (None, "", "all"):
        raise ValueError("Status filter must be all, passed, or failed.")
    return conditions


def list_students(
    db: Session,
    *,
    search: str | None = None,
    name_contains: str | None = None,
    status: str | None = None,
    sort: str = "id",
    direction: str = "asc",
    page: int = 1,
    page_size: int = 10,
) -> StudentPage:
    if sort not in SORTS:
        raise ValueError("Sort field is not supported.")
    if direction not in {"asc", "desc"}:
        raise ValueError("Sort direction is not supported.")

    threshold = get_passing_grade(db)
    conditions = _conditions(search, name_contains, status, threshold)
    total = db.scalar(select(func.count()).select_from(StudentRecord).where(*conditions)) or 0
    order = SORTS[sort].desc() if direction == "desc" else SORTS[sort].asc()
    rows = db.scalars(
        select(StudentRecord)
        .where(*conditions)
        .order_by(order, StudentRecord.id.asc())
        .offset((page - 1) * page_size)
        .limit(page_size)
    ).all()
    pages = ceil(total / page_size) if total else 0
    return StudentPage(
        items=[to_student_out(row, threshold) for row in rows],
        total=total,
        page=page,
        page_size=page_size,
        pages=pages,
        passing_grade=threshold,
    )


def get_student(db: Session, student_id: int) -> StudentOut:
    student = db.get(StudentRecord, student_id)
    if student is None:
        raise LookupError("Student not found.")
    return to_student_out(student, get_passing_grade(db))


def create_student(
    db: Session,
    *,
    name: str,
    age: int,
    grade: float,
    actor_email: str,
    student_id: int | None = None,
) -> StudentOut:
    validate_student_fields(name, age, grade)
    if student_id is None:
        student_id = next_student_id(db)
    elif student_id < 1:
        raise ValueError("Student ID must be a positive number.")
    elif db.get(StudentRecord, student_id) is not None:
        raise ValueError(f"Student ID {student_id} already exists.")

    record = StudentRecord(id=student_id, name=name, age=age, grade=grade)
    db.add(record)
    record_audit(db, actor_email, "create", "student", str(student_id), name)
    db.commit()
    db.refresh(record)
    return to_student_out(record, get_passing_grade(db))


def update_student(
    db: Session,
    student_id: int,
    *,
    name: str,
    age: int,
    grade: float,
    actor_email: str,
) -> StudentOut:
    record = db.get(StudentRecord, student_id)
    if record is None:
        raise LookupError("Student not found.")
    validate_student_fields(name, age, grade)
    record.name = name
    record.age = age
    record.grade = grade
    record_audit(db, actor_email, "update", "student", str(student_id), name)
    db.commit()
    db.refresh(record)
    return to_student_out(record, get_passing_grade(db))


def delete_student(db: Session, student_id: int, actor_email: str) -> None:
    record = db.get(StudentRecord, student_id)
    if record is None:
        raise LookupError("Student not found.")
    db.delete(record)
    record_audit(db, actor_email, "delete", "student", str(student_id), record.name)
    db.commit()


def _row_grade(row: dict) -> float:
    raw = row.get("grade", row.get("grades"))
    if raw is None or str(raw).strip() == "":
        raise ValueError("Grade is required.")
    return float(raw)


def _row_age(row: dict) -> int:
    raw = row.get("age")
    if raw is None or str(raw).strip() == "":
        raise ValueError("Age is required.")
    number = float(raw)
    if not number.is_integer():
        raise ValueError("Age must be a whole number.")
    return int(number)


def import_student_rows(db: Session, rows: list[dict], actor_email: str) -> ImportResult:
    created = 0
    skipped: list[ImportIssue] = []
    for index, row in enumerate(rows, start=1):
        try:
            name = str(row.get("name", ""))
            age = _row_age(row)
            grade = _row_grade(row)
            raw_id = row.get("id")
            student_id = None
            if raw_id not in (None, ""):
                student_id = int(raw_id)
                if db.get(StudentRecord, student_id) is not None:
                    skipped.append(ImportIssue(row=index, message=f"Student ID {student_id} already exists."))
                    continue
            create_student(
                db,
                name=name,
                age=age,
                grade=grade,
                actor_email=actor_email,
                student_id=student_id,
            )
            created += 1
        except (ValueError, TypeError) as exc:
            db.rollback()
            skipped.append(ImportIssue(row=index, message=str(exc)))
    record_audit(db, actor_email, "import", "student", "", f"created={created}; skipped={len(skipped)}")
    db.commit()
    return ImportResult(created=created, skipped=skipped)


def students_as_csv(students: list[StudentOut]) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["id", "name", "age", "grade", "status"])
    for student in students:
        writer.writerow(
            [
                student.id,
                student.name,
                student.age,
                f"{student.grade:.2f}",
                "passed" if student.passed else "failed",
            ]
        )
    return buffer.getvalue()


def all_students(db: Session) -> list[StudentOut]:
    threshold = get_passing_grade(db)
    rows = db.scalars(select(StudentRecord).order_by(StudentRecord.id.asc())).all()
    return [to_student_out(row, threshold) for row in rows]
