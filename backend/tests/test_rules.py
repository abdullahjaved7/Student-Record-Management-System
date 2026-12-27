from app.core.limiter import RateLimiter
from app.services.rules import build_insights, validate_student_fields


def test_rate_limiter_blocks_after_the_limit():
    limiter = RateLimiter(limit=2, window_seconds=60)
    assert limiter.allow("client") is True
    assert limiter.allow("client") is True
    assert limiter.allow("client") is False


def test_validate_student_fields_rejects_the_same_bounds_as_the_domain():
    validate_student_fields("Abdullah", 20, 40)
    for name, age, grade in ((" ", 20, 40), ("Abdullah", -1, 40), ("Abdullah", 20, 101)):
        try:
            validate_student_fields(name, age, grade)
            raise AssertionError("expected ValueError")
        except ValueError:
            pass


def test_insights_are_empty_without_students():
    assert build_insights(0, 0, 0, 0, None, None, 40) == ["No students have been registered yet."]


def test_insights_describe_a_passing_cohort():
    insights = build_insights(2, 2, 0, 88.5, 90, 87, 40)
    assert "2 of 2 students are at or above the pass mark of 40." in insights
    assert any("88.50" in line for line in insights)
