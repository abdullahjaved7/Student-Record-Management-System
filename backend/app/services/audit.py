from sqlalchemy.orm import Session

from app.models.entities import AuditLog, Setting


def record_audit(
    db: Session,
    actor_email: str,
    action: str,
    entity: str,
    entity_id: str = "",
    detail: str = "",
) -> None:
    db.add(
        AuditLog(
            actor_email=actor_email,
            action=action,
            entity=entity,
            entity_id=str(entity_id),
            detail=detail,
        )
    )


def get_passing_grade(db: Session) -> float:
    row = db.get(Setting, "passing_grade")
    if row is None:
        return 40.0
    return float(row.value)


def set_passing_grade(db: Session, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Passing grade must be between 0 - 100")
    if value < 0 or value > 100:
        raise ValueError("Passing grade must be between 0 - 100")
    stored = f"{float(value):.2f}".rstrip("0").rstrip(".")
    row = db.get(Setting, "passing_grade")
    if row is None:
        db.add(Setting(key="passing_grade", value=stored))
    else:
        row.value = stored
    return float(stored)
