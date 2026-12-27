import time
from collections import defaultdict


class RateLimiter:
    def __init__(self, limit: int, window_seconds: int) -> None:
        self.limit = limit
        self.window_seconds = window_seconds
        self._hits: dict[str, list[float]] = defaultdict(list)

    def allow(self, key: str) -> bool:
        now = time.monotonic()
        recent = [stamp for stamp in self._hits[key] if now - stamp < self.window_seconds]
        if len(recent) >= self.limit:
            self._hits[key] = recent
            return False
        recent.append(now)
        self._hits[key] = recent
        return True


login_limiter = RateLimiter(limit=10, window_seconds=60)


def configure_login_limiter(limit: int, window_seconds: int) -> None:
    login_limiter.limit = limit
    login_limiter.window_seconds = window_seconds
    login_limiter._hits.clear()
