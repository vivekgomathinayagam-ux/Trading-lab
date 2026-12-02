"""Loop health for the heartbeat (read-only bookkeeping; never blocks or changes an order).

Why: on Dec 1-2 2026 every in-hours loop failed (Tradier sandbox 401) but the off-hours loop, which makes no
broker call, wrote heartbeat "ok" after the close, and only that heartbeat reached the data branch. This
tracker remembers in-hours failures until the next in-hours loop that succeeds, so the heartbeat reads
"degraded" (off hours, or between errors) or "error" (the current loop failed) instead of "ok".
"""
from __future__ import annotations

from datetime import datetime


class LoopHealth:
    def __init__(self) -> None:
        self.fail_streak = 0            # consecutive failed in-hours loops
        self.errors_since_ok = 0        # failed in-hours loops since the last good in-hours loop
        self.last_error = ""
        self.last_error_at = ""
        self.last_good_in_hours_at = ""

    def record_ok(self, t: datetime, in_hours: bool) -> None:
        if in_hours:
            self.fail_streak = 0
            self.errors_since_ok = 0
            self.last_good_in_hours_at = t.isoformat(timespec="seconds")

    def record_error(self, t: datetime, in_hours: bool, err: str) -> None:
        self.last_error = str(err)[:300]
        self.last_error_at = t.isoformat(timespec="seconds")
        if in_hours:
            self.fail_streak += 1
            self.errors_since_ok += 1

    def status(self) -> str:
        """'ok' unless in-hours loops have failed since the last good in-hours loop."""
        return "degraded" if self.errors_since_ok > 0 else "ok"

    def fields(self) -> dict:
        return {"fail_streak": self.fail_streak, "errors_since_ok": self.errors_since_ok,
                "last_error": self.last_error, "last_error_at": self.last_error_at,
                "last_good_in_hours_at": self.last_good_in_hours_at}

    def should_alert(self) -> bool:
        """Alert on the 1st, 5th, then every 60th consecutive in-hours failure (no minute-by-minute spam)."""
        n = self.fail_streak
        return n == 1 or n == 5 or (n > 0 and n % 60 == 0)
