import json
import sys
from pathlib import Path

from app.db.session import SessionLocal
from app.services.bootstrap import init_database
from app.services.students import import_student_rows

ROOT = Path(__file__).resolve().parents[3]


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data.json"
    if not path.exists():
        print(f"No JSON file found at {path}. Nothing was imported.")
        return
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise SystemExit("The JSON file must contain a list of student records.")
    init_database()
    db = SessionLocal()
    try:
        result = import_student_rows(db, payload, "json-import@localhost")
    finally:
        db.close()
    print(f"Imported {result.created} students. Skipped {len(result.skipped)}.")
    for issue in result.skipped:
        print(f"Row {issue.row}: {issue.message}")


if __name__ == "__main__":
    main()
