# Student Record Management System

A full-stack student record platform. The original Python console application is still included. The web application stores records in a relational database, calculates academic results from those records, and provides authenticated access for administrators and teachers.

## Features

- Register, view, update, search, filter, sort, and paginate students
- Automatic student IDs, using one more than the highest existing ID
- Exact case-insensitive name search, plus a partial-name filter
- Pass and fail status from a configurable pass mark, defaulting to 40
- Dashboard and analytics calculated from stored records
- CSV import and export, PDF reports, and printable student profiles
- Administrator and teacher accounts with role checks on the API and the interface
- Light and dark appearance
- JSON import that preserves existing student IDs and skips duplicates

## Technology

- React, TypeScript, Tailwind CSS, Recharts
- FastAPI, Pydantic, SQLAlchemy, Alembic
- PostgreSQL, with SQLite available for local development
- Pytest, Vitest, Playwright
- Docker Compose and GitHub Actions

## Architecture

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the system diagram, database schema, role matrix, and API list.

The console modules `student.py`, `student_manager.py`, and `storage.py` are unchanged. The web API calls `Student` so age, grade, and name validation stay the same as the original tests.

## Local development

### 1. Backend

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements-dev.txt
cp .env.example .env
```

PostgreSQL can also be run locally without Docker. After creating a database named `srms`, keep the PostgreSQL `DATABASE_URL` from `.env.example`, apply migrations, and import JSON records:

```bash
cd backend
../.venv/bin/alembic upgrade head
../.venv/bin/python -m app.db.import_json ../data.json
```

For a local run without PostgreSQL, set this in `.env`:

```bash
DATABASE_URL=sqlite:///./srms.db
JWT_SECRET=replace-with-a-long-random-secret
SEED_DEMO_DATA=true
```

Start the API from the `backend` directory:

```bash
cd backend
../.venv/bin/uvicorn app.main:app --reload --port 8000
```

API documentation: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

The first start creates the administrator from `ADMIN_EMAIL` and `ADMIN_PASSWORD`. Change the password before any shared deployment.

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open [http://127.0.0.1:5173](http://127.0.0.1:5173).

### 3. Import existing JSON records

`data.json` is not committed. If the file is present in the repository root:

```bash
cd backend
../.venv/bin/python -m app.db.import_json ../data.json
```

The import inserts IDs that are not already stored. It does not overwrite or delete existing students.

## Docker

Docker Desktop is required for this path.

```bash
cp .env.example .env
docker compose up --build
```

The web application is then available at [http://127.0.0.1:8080](http://127.0.0.1:8080). Compose starts PostgreSQL, applies migrations, and seeds the administrator account.

## Environment variables

| Variable | Purpose |
| --- | --- |
| `DATABASE_URL` | PostgreSQL or SQLite connection string |
| `JWT_SECRET` | Secret used to sign access tokens |
| `ADMIN_EMAIL` | Seeded administrator email |
| `ADMIN_PASSWORD` | Seeded administrator password |
| `ADMIN_NAME` | Seeded administrator name |
| `SEED_DEMO_DATA` | Insert sample students only when the student table is empty |
| `CORS_ORIGINS` | Comma-separated browser origins |
| `RATE_LIMIT_ENABLED` | Limit repeated sign-in attempts |
| `AUTO_CREATE_SCHEMA` | Create tables automatically for SQLite development |

Do not commit `.env`, database files, or `data.json`.

## Tests

```bash
source .venv/bin/activate
pytest -q tests
cd backend && ../.venv/bin/pytest -q
cd ../frontend && npm test && npm run build
```

Playwright checks the sign-in page and the not-found page:

```bash
cd frontend
npx playwright install chromium
npm run e2e
```

## Deployment

1. Set a strong `JWT_SECRET` and a unique administrator password.
2. Point `DATABASE_URL` at PostgreSQL.
3. Run `alembic upgrade head` from `backend`.
4. Serve the FastAPI app behind HTTPS.
5. Build the frontend with `npm run build` and serve `frontend/dist`, proxying `/api` to the API.

## Security

- Passwords are hashed with bcrypt.
- API routes require a bearer token, except sign-in and health.
- Teachers cannot delete students, change the pass mark, or manage users.
- Input is validated on the server with the original student rules.
- Database access uses SQLAlchemy rather than string-built SQL.
- Sign-in attempts are rate limited.
- Administrative actions are written to the audit log.
- CORS is limited to configured origins.

## Screenshots

![Dashboard](docs/screenshots/dashboard.png)

![Analytics](docs/screenshots/analytics.png)

## Console application

The original menu still runs with:

```bash
python main.py
```

It continues to use JSON storage and is covered by the existing unit and integration tests.

## Author

Abdullah Javed
