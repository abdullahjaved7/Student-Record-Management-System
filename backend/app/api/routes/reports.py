import csv
import io

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import Response
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.db.session import get_db
from app.models.entities import User
from app.services.analytics import analytics
from app.services.audit import get_passing_grade
from app.services.reports import analytics_pdf, profile_pdf, students_pdf
from app.services.students import all_students, get_student, students_as_csv

router = APIRouter(prefix="/api/reports", tags=["reports"])


def _file(content: bytes | str, media_type: str, filename: str) -> Response:
    return Response(
        content=content,
        media_type=media_type,
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )


@router.get("/students.csv")
def students_csv(db: Session = Depends(get_db), user: User = Depends(get_current_user)) -> Response:
    return _file(students_as_csv(all_students(db)), "text/csv", "students.csv")


@router.get("/students.pdf")
def students_report_pdf(db: Session = Depends(get_db), user: User = Depends(get_current_user)) -> Response:
    return _file(students_pdf(all_students(db), get_passing_grade(db)), "application/pdf", "students.pdf")


@router.get("/students/{student_id}.pdf")
def student_profile_pdf(
    student_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> Response:
    try:
        student = get_student(db, student_id)
    except LookupError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
    return _file(profile_pdf(student, get_passing_grade(db)), "application/pdf", f"student-{student_id}.pdf")


@router.get("/analytics.csv")
def analytics_csv(db: Session = Depends(get_db), user: User = Depends(get_current_user)) -> Response:
    report = analytics(db)
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["metric", "value"])
    writer.writerow(["total", report.total])
    writer.writerow(["passed", report.passed])
    writer.writerow(["failed", report.failed])
    writer.writerow(["pass_rate", report.pass_rate])
    writer.writerow(["fail_rate", report.fail_rate])
    writer.writerow(["average_grade", report.average_grade])
    writer.writerow(["highest_grade", "" if report.highest_grade is None else report.highest_grade])
    writer.writerow(["lowest_grade", "" if report.lowest_grade is None else report.lowest_grade])
    writer.writerow(["passing_grade", report.passing_grade])
    for bucket in report.distribution:
        writer.writerow([f"distribution_{bucket.label}", bucket.count])
    return _file(buffer.getvalue(), "text/csv", "analytics.csv")


@router.get("/analytics.pdf")
def analytics_report_pdf(db: Session = Depends(get_db), user: User = Depends(get_current_user)) -> Response:
    return _file(analytics_pdf(analytics(db)), "application/pdf", "analytics.pdf")
