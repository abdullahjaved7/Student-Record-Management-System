from fastapi import APIRouter

from app.api.routes import analytics, auth, reports, settings, students, users

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(students.router)
api_router.include_router(analytics.router)
api_router.include_router(reports.router)
api_router.include_router(users.router)
api_router.include_router(settings.router)
