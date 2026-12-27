from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    full_name: str
    role: str
    is_active: bool
    created_at: datetime


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=72)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


class ProfileUpdate(BaseModel):
    full_name: str = Field(min_length=1, max_length=200)


class PasswordChange(BaseModel):
    current_password: str = Field(min_length=1, max_length=72)
    new_password: str = Field(min_length=8, max_length=72)


class UserCreate(BaseModel):
    email: EmailStr
    full_name: str = Field(min_length=1, max_length=200)
    password: str = Field(min_length=8, max_length=72)
    role: str


class UserUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=1, max_length=200)
    role: str | None = None
    is_active: bool | None = None
    password: str | None = Field(default=None, min_length=8, max_length=72)


class StudentIn(BaseModel):
    name: str = Field(max_length=200)
    age: int
    grade: float


class StudentOut(BaseModel):
    id: int
    name: str
    age: int
    grade: float
    passed: bool
    created_at: datetime
    updated_at: datetime


class StudentPage(BaseModel):
    items: list[StudentOut]
    total: int
    page: int
    page_size: int
    pages: int
    passing_grade: float


class ImportIssue(BaseModel):
    row: int
    message: str


class ImportResult(BaseModel):
    created: int
    skipped: list[ImportIssue]


class DistributionBucket(BaseModel):
    label: str
    count: int


class AnalyticsOut(BaseModel):
    total: int
    passed: int
    failed: int
    pass_rate: float
    fail_rate: float
    average_grade: float
    highest_grade: float | None
    lowest_grade: float | None
    passing_grade: float
    top_student: StudentOut | None
    bottom_student: StudentOut | None
    highest_grade_students: list[StudentOut]
    lowest_grade_students: list[StudentOut]
    distribution: list[DistributionBucket]
    insights: list[str]


class SettingOut(BaseModel):
    passing_grade: float


class SettingUpdate(BaseModel):
    passing_grade: float
