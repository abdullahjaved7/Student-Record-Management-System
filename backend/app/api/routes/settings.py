from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.deps import get_current_user, require_admin
from app.db.session import get_db
from app.models.entities import User
from app.schemas.api import SettingOut, SettingUpdate
from app.services.audit import get_passing_grade, record_audit, set_passing_grade

router = APIRouter(prefix="/api/settings", tags=["settings"])


@router.get("", response_model=SettingOut)
def read_settings(db: Session = Depends(get_db), user: User = Depends(get_current_user)) -> SettingOut:
    return SettingOut(passing_grade=get_passing_grade(db))


@router.put("", response_model=SettingOut)
def update_settings(
    payload: SettingUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(require_admin),
) -> SettingOut:
    passing_grade = set_passing_grade(db, payload.passing_grade)
    record_audit(db, user.email, "update", "settings", "passing_grade", str(passing_grade))
    db.commit()
    return SettingOut(passing_grade=passing_grade)
