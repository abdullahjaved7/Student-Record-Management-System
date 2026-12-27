from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.entities import StudentRecord
from app.schemas.api import AnalyticsOut, DistributionBucket
from app.services.audit import get_passing_grade
from app.services.presentation import grade_value, is_passing, to_student_out
from app.services.rules import build_insights

BUCKETS = (
    (0, 39.99, "0–39"),
    (40, 49.99, "40–49"),
    (50, 59.99, "50–59"),
    (60, 69.99, "60–69"),
    (70, 79.99, "70–79"),
    (80, 89.99, "80–89"),
    (90, 100, "90–100"),
)


def analytics(db: Session) -> AnalyticsOut:
    threshold = get_passing_grade(db)
    total = db.scalar(select(func.count()).select_from(StudentRecord)) or 0
    rows = db.scalars(select(StudentRecord)).all()
    passed = sum(1 for row in rows if is_passing(grade_value(row.grade), threshold))
    failed = total - passed
    average = 0.0
    highest = None
    lowest = None
    if total:
        grades = [grade_value(row.grade) for row in rows]
        average = sum(grades) / total
        highest = max(grades)
        lowest = min(grades)

    top = db.scalars(
        select(StudentRecord).order_by(StudentRecord.grade.desc(), StudentRecord.id.asc()).limit(1)
    ).first()
    bottom = db.scalars(
        select(StudentRecord).order_by(StudentRecord.grade.asc(), StudentRecord.id.asc()).limit(1)
    ).first()

    leaders = []
    trailers = []
    if top is not None:
        leaders = db.scalars(
            select(StudentRecord)
            .where(StudentRecord.grade == top.grade)
            .order_by(StudentRecord.id.asc())
        ).all()
    if bottom is not None:
        trailers = db.scalars(
            select(StudentRecord)
            .where(StudentRecord.grade == bottom.grade)
            .order_by(StudentRecord.id.asc())
        ).all()

    distribution = []
    for low, high, label in BUCKETS:
        count = sum(1 for row in rows if low <= grade_value(row.grade) <= high)
        distribution.append(DistributionBucket(label=label, count=count))

    pass_rate = round((passed / total) * 100, 2) if total else 0.0
    fail_rate = round((failed / total) * 100, 2) if total else 0.0
    return AnalyticsOut(
        total=total,
        passed=passed,
        failed=failed,
        pass_rate=pass_rate,
        fail_rate=fail_rate,
        average_grade=round(average, 2),
        highest_grade=highest,
        lowest_grade=lowest,
        passing_grade=threshold,
        top_student=to_student_out(top, threshold) if top else None,
        bottom_student=to_student_out(bottom, threshold) if bottom else None,
        highest_grade_students=[to_student_out(row, threshold) for row in leaders],
        lowest_grade_students=[to_student_out(row, threshold) for row in trailers],
        distribution=distribution,
        insights=build_insights(total, passed, failed, round(average, 2), highest, lowest, threshold),
    )
