from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.entities import User
from app.schemas.api import UserCreate, UserUpdate
from app.services.audit import record_audit


def list_users(db: Session) -> list[User]:
    return list(db.scalars(select(User).order_by(User.id.asc())).all())


def active_admin_count(db: Session) -> int:
    return db.scalar(
        select(func.count()).select_from(User).where(User.role == "admin", User.is_active.is_(True))
    ) or 0


def create_user(db: Session, payload: UserCreate, actor_email: str) -> User:
    if payload.role not in {"admin", "teacher"}:
        raise ValueError("Role must be admin or teacher.")
    email = payload.email.lower()
    existing = db.scalar(select(User).where(func.lower(User.email) == email))
    if existing is not None:
        raise ValueError("An account with that email already exists.")
    user = User(
        email=email,
        full_name=payload.full_name.strip(),
        password_hash=hash_password(payload.password),
        role=payload.role,
        is_active=True,
    )
    db.add(user)
    db.flush()
    record_audit(db, actor_email, "create", "user", str(user.id), email)
    db.commit()
    db.refresh(user)
    return user


def update_user(db: Session, user_id: int, payload: UserUpdate, actor: User) -> User:
    user = db.get(User, user_id)
    if user is None:
        raise LookupError("User not found.")
    if payload.role is not None and payload.role not in {"admin", "teacher"}:
        raise ValueError("Role must be admin or teacher.")

    losing_admin = user.role == "admin" and user.is_active and (
        (payload.role is not None and payload.role != "admin")
        or payload.is_active is False
    )
    if losing_admin and active_admin_count(db) <= 1:
        raise ValueError("The last active administrator cannot be removed.")

    if payload.full_name is not None:
        user.full_name = payload.full_name.strip()
    if payload.role is not None:
        user.role = payload.role
    if payload.is_active is not None:
        user.is_active = payload.is_active
    if payload.password is not None:
        user.password_hash = hash_password(payload.password)
    record_audit(db, actor.email, "update", "user", str(user.id), user.email)
    db.commit()
    db.refresh(user)
    return user
