from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.security import hash_password
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.models.entities import Setting, StudentRecord, User
from app.services.students import create_student

DEMO_STUDENTS = (
    ("Hana Iqbal", 20, 91),
    ("Jonas Keller", 22, 76),
    ("Mei Lin", 19, 64),
    ("Omar Farouk", 21, 38),
    ("Priya Nair", 23, 88),
    ("Leo Martins", 20, 54),
    ("Sara Novak", 24, 41),
    ("Jonah Ellis", 22, 29),
)


def ensure_settings(db: Session) -> None:
    if db.get(Setting, "passing_grade") is None:
        db.add(Setting(key="passing_grade", value="40"))


def ensure_admin(db: Session) -> None:
    settings = get_settings()
    email = settings.admin_email.lower()
    exists = db.scalar(select(User).where(func.lower(User.email) == email))
    if exists is not None:
        return
    db.add(
        User(
            email=email,
            full_name=settings.admin_name,
            password_hash=hash_password(settings.admin_password),
            role="admin",
            is_active=True,
        )
    )


def ensure_demo_students(db: Session) -> None:
    settings = get_settings()
    if not settings.seed_demo_data:
        return
    count = db.scalar(select(func.count()).select_from(StudentRecord)) or 0
    if count:
        return
    for name, age, grade in DEMO_STUDENTS:
        create_student(db, name=name, age=age, grade=grade, actor_email="seed@localhost")


def init_database() -> None:
    settings = get_settings()
    if settings.auto_create_schema or settings.database_url.startswith("sqlite"):
        Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        ensure_settings(db)
        ensure_admin(db)
        db.commit()
        ensure_demo_students(db)
    finally:
        db.close()
