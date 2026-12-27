import csv
import io

from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile, status
from fastapi.responses import Response
from sqlalchemy.orm import Session

from app.core.deps import get_current_user, require_admin
from app.db.session import get_db
from app.models.entities import User
from app.schemas.api import ImportResult, StudentIn, StudentOut, StudentPage
from app.services import students as student_service

router = APIRouter(prefix="/api/students", tags=["students"])


def _not_found(exc: LookupError) -> HTTPException:
    return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))


@router.get("", response_model=StudentPage)
def list_students(
    search: str | None = None,
    name_contains: str | None = None,
    status_filter: str | None = Query(default=None, alias="status"),
    sort: str = "id",
    direction: str = "asc",
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> StudentPage:
    return student_service.list_students(
        db,
        search=search,
        name_contains=name_contains,
        status=status_filter,
        sort=sort,
        direction=direction,
        page=page,
        page_size=page_size,
    )


@router.get("/export")
def export_students(
    search: str | None = None,
    name_contains: str | None = None,
    status_filter: str | None = Query(default=None, alias="status"),
    sort: str = "id",
    direction: str = "asc",
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> Response:
    page = student_service.list_students(
        db,
        search=search,
        name_contains=name_contains,
        status=status_filter,
        sort=sort,
        direction=direction,
        page=1,
        page_size=100,
    )
    # Export every matching row, not only the first page.
    collected = list(page.items)
    current = 2
    while current <= page.pages:
        extra = student_service.list_students(
            db,
            search=search,
            name_contains=name_contains,
            status=status_filter,
            sort=sort,
            direction=direction,
            page=current,
            page_size=100,
        )
        collected.extend(extra.items)
        current += 1
    csv_text = student_service.students_as_csv(collected)
    return Response(
        content=csv_text,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=students.csv"},
    )


@router.post("/import", response_model=ImportResult)
async def import_students(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> ImportResult:
    raw = await file.read()
    if len(raw) > 1_000_000:
        raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail="The file is larger than 1 MB.")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="The file must be UTF-8 CSV.") from exc
    reader = csv.DictReader(io.StringIO(text))
    if reader.fieldnames is None or "name" not in reader.fieldnames or "age" not in reader.fieldnames:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="CSV must include name, age, and grade columns.")
    if "grade" not in reader.fieldnames and "grades" not in reader.fieldnames:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="CSV must include name, age, and grade columns.")
    return student_service.import_student_rows(db, list(reader), user.email)


@router.post("", response_model=StudentOut, status_code=status.HTTP_201_CREATED)
def create_student(
    payload: StudentIn,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> StudentOut:
    return student_service.create_student(
        db,
        name=payload.name,
        age=payload.age,
        grade=payload.grade,
        actor_email=user.email,
    )


@router.get("/{student_id}", response_model=StudentOut)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> StudentOut:
    try:
        return student_service.get_student(db, student_id)
    except LookupError as exc:
        raise _not_found(exc) from exc


@router.put("/{student_id}", response_model=StudentOut)
def update_student(
    student_id: int,
    payload: StudentIn,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> StudentOut:
    try:
        return student_service.update_student(
            db,
            student_id,
            name=payload.name,
            age=payload.age,
            grade=payload.grade,
            actor_email=user.email,
        )
    except LookupError as exc:
        raise _not_found(exc) from exc


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(require_admin),
) -> None:
    try:
        student_service.delete_student(db, student_id, user.email)
    except LookupError as exc:
        raise _not_found(exc) from exc
