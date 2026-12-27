import json
from pathlib import Path

from fastapi.testclient import TestClient


def auth_header(client: TestClient, email: str = "admin@example.com", password: str = "Adminpass1") -> dict[str, str]:
    response = client.post("/api/auth/login", json={"email": email, "password": password})
    assert response.status_code == 200, response.text
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_login_rejects_a_bad_password(client):
    response = client.post("/api/auth/login", json={"email": "admin@example.com", "password": "wrong-password"})
    assert response.status_code == 401


def test_students_require_authentication(client):
    response = client.get("/api/students")
    assert response.status_code == 401


def test_admin_can_register_search_update_and_delete(client):
    headers = auth_header(client)
    created = client.post("/api/students", headers=headers, json={"name": "Abdullah", "age": 20, "grade": 40})
    assert created.status_code == 201
    assert created.json()["id"] == 1
    assert created.json()["passed"] is True

    second = client.post("/api/students", headers=headers, json={"name": "Anwaar", "age": 23, "grade": 39})
    assert second.json()["id"] == 2
    assert second.json()["passed"] is False

    by_id = client.get("/api/students", headers=headers, params={"search": "1"})
    assert by_id.json()["total"] == 1
    assert by_id.json()["items"][0]["name"] == "Abdullah"

    by_name = client.get("/api/students", headers=headers, params={"search": "ABDULLAH"})
    assert by_name.json()["total"] == 1

    partial = client.get("/api/students", headers=headers, params={"search": "Abdu"})
    assert partial.json()["total"] == 0

    contains = client.get("/api/students", headers=headers, params={"name_contains": "bdu"})
    assert contains.json()["total"] == 1

    failed = client.get("/api/students", headers=headers, params={"status": "failed"})
    assert failed.json()["total"] == 1
    assert failed.json()["items"][0]["name"] == "Anwaar"

    updated = client.put("/api/students/2", headers=headers, json={"name": "Salman", "age": 25, "grade": 78})
    assert updated.status_code == 200
    assert updated.json()["name"] == "Salman"
    assert updated.json()["passed"] is True

    deleted = client.delete("/api/students/1", headers=headers)
    assert deleted.status_code == 204
    missing = client.get("/api/students/1", headers=headers)
    assert missing.status_code == 404


def test_next_id_is_one_above_the_highest_existing_id(client):
    headers = auth_header(client)
    imported = client.post(
        "/api/students/import",
        headers=headers,
        files={"file": ("students.csv", "id,name,age,grade\n4,Anwaar,23,87\n", "text/csv")},
    )
    assert imported.status_code == 200
    assert imported.json()["created"] == 1
    created = client.post("/api/students", headers=headers, json={"name": "Ali", "age": 21, "grade": 70})
    assert created.json()["id"] == 5


def test_invalid_grade_is_rejected(client):
    headers = auth_header(client)
    response = client.post("/api/students", headers=headers, json={"name": "Abdullah", "age": 20, "grade": 101})
    assert response.status_code == 422
    assert response.json()["detail"] == "Grades must be between 0 - 100"


def test_empty_name_is_rejected(client):
    headers = auth_header(client)
    response = client.post("/api/students", headers=headers, json={"name": " ", "age": 20, "grade": 50})
    assert response.status_code == 422
    assert response.json()["detail"] == "Enter a valid name."


def test_pagination_and_sorting(client):
    headers = auth_header(client)
    for name, grade in (("Cara", 50), ("Bea", 80), ("Ada", 60)):
        client.post("/api/students", headers=headers, json={"name": name, "age": 20, "grade": grade})
    page = client.get("/api/students", headers=headers, params={"sort": "name", "direction": "asc", "page": 2, "page_size": 1})
    body = page.json()
    assert body["total"] == 3
    assert body["pages"] == 3
    assert body["items"][0]["name"] == "Bea"


def test_analytics_use_database_records_and_tie_break_by_lowest_id(client):
    headers = auth_header(client)
    client.post("/api/students", headers=headers, json={"name": "Abdullah", "age": 20, "grade": 98})
    client.post("/api/students", headers=headers, json={"name": "Anwaar", "age": 23, "grade": 39})
    client.post("/api/students", headers=headers, json={"name": "Mudassir", "age": 22, "grade": 98})
    report = client.get("/api/analytics", headers=headers).json()
    assert report["total"] == 3
    assert report["passed"] == 2
    assert report["failed"] == 1
    assert report["average_grade"] == 78.33
    assert report["highest_grade"] == 98
    assert report["lowest_grade"] == 39
    assert report["top_student"]["id"] == 1
    assert report["bottom_student"]["name"] == "Anwaar"
    assert sum(bucket["count"] for bucket in report["distribution"]) == 3
    assert report["insights"]


def test_changing_the_pass_mark_changes_status(client):
    headers = auth_header(client)
    client.post("/api/students", headers=headers, json={"name": "Abdullah", "age": 20, "grade": 80})
    updated = client.put("/api/settings", headers=headers, json={"passing_grade": 90})
    assert updated.status_code == 200
    student = client.get("/api/students/1", headers=headers).json()
    assert student["passed"] is False
    report = client.get("/api/analytics", headers=headers).json()
    assert report["passed"] == 0
    assert report["failed"] == 1


def test_teacher_cannot_delete_students_or_change_settings(client):
    admin = auth_header(client)
    created = client.post(
        "/api/users",
        headers=admin,
        json={"email": "teacher@example.com", "full_name": "Class Teacher", "password": "Teacherpass1", "role": "teacher"},
    )
    assert created.status_code == 201
    client.post("/api/students", headers=admin, json={"name": "Abdullah", "age": 20, "grade": 70})
    teacher = auth_header(client, "teacher@example.com", "Teacherpass1")
    assert client.delete("/api/students/1", headers=teacher).status_code == 403
    assert client.put("/api/settings", headers=teacher, json={"passing_grade": 50}).status_code == 403
    assert client.get("/api/users", headers=teacher).status_code == 403
    assert client.post("/api/students", headers=teacher, json={"name": "Ali", "age": 19, "grade": 55}).status_code == 201


def test_import_skips_existing_ids_and_does_not_overwrite(client):
    headers = auth_header(client)
    client.post("/api/students", headers=headers, json={"name": "Abdullah", "age": 20, "grade": 90})
    result = client.post(
        "/api/students/import",
        headers=headers,
        files={"file": ("students.csv", "id,name,age,grade\n1,Changed,21,10\n2,Mei Lin,19,64\n", "text/csv")},
    )
    body = result.json()
    assert body["created"] == 1
    assert body["skipped"][0]["message"] == "Student ID 1 already exists."
    original = client.get("/api/students/1", headers=headers).json()
    assert original["name"] == "Abdullah"
    assert original["grade"] == 90


def test_reports_export_live_records(client):
    headers = auth_header(client)
    client.post("/api/students", headers=headers, json={"name": "Abdullah", "age": 20, "grade": 90})
    csv_response = client.get("/api/reports/students.csv", headers=headers)
    assert csv_response.status_code == 200
    assert "Abdullah" in csv_response.text
    pdf = client.get("/api/reports/students.pdf", headers=headers)
    assert pdf.status_code == 200
    assert pdf.content.startswith(b"%PDF")
    profile = client.get("/api/reports/students/1.pdf", headers=headers)
    assert profile.content.startswith(b"%PDF")
    stats = client.get("/api/reports/analytics.csv", headers=headers)
    assert "total,1" in stats.text


def test_profile_update_and_password_change(client):
    headers = auth_header(client)
    updated = client.patch("/api/auth/me", headers=headers, json={"full_name": "Amina Rahman"})
    assert updated.status_code == 200
    assert updated.json()["full_name"] == "Amina Rahman"
    changed = client.post(
        "/api/auth/me/password",
        headers=headers,
        json={"current_password": "Adminpass1", "new_password": "Newpass12"},
    )
    assert changed.status_code == 204
    assert client.post("/api/auth/login", json={"email": "admin@example.com", "password": "Adminpass1"}).status_code == 401
    assert client.post("/api/auth/login", json={"email": "admin@example.com", "password": "Newpass12"}).status_code == 200


def test_last_admin_cannot_be_deactivated(client):
    headers = auth_header(client)
    me = client.get("/api/auth/me", headers=headers).json()
    response = client.patch(f"/api/users/{me['id']}", headers=headers, json={"is_active": False})
    assert response.status_code == 422


def test_json_import_preserves_ids_and_skips_duplicates(client, tmp_path: Path):
    headers = auth_header(client)
    client.post("/api/students", headers=headers, json={"name": "Existing", "age": 20, "grade": 50})
    source = tmp_path / "data.json"
    source.write_text(
        json.dumps(
            [
                {"id": 1, "name": "Should Not Replace", "age": 21, "grades": 10},
                {"id": 4, "name": "Anwaar", "age": 23, "grades": 87},
            ]
        ),
        encoding="utf-8",
    )
    from app.db.session import SessionLocal
    from app.services.students import import_student_rows

    db = SessionLocal()
    try:
        result = import_student_rows(db, json.loads(source.read_text(encoding="utf-8")), "json-import@localhost")
    finally:
        db.close()
    assert result.created == 1
    assert client.get("/api/students/1", headers=headers).json()["name"] == "Existing"
    imported = client.get("/api/students/4", headers=headers).json()
    assert imported["name"] == "Anwaar"
    assert imported["grade"] == 87
