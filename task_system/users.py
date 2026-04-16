from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Dict, Optional


@dataclass(slots=True)
class UserQuota:
    quota_per_day: int
    executed_today: int = 0
    last_reset: Optional[date] = None

    def reset_if_new_day(self, today: date) -> None:
        if self.last_reset != today:
            self.executed_today = 0
            self.last_reset = today

    def can_execute(self) -> bool:
        return self.executed_today < self.quota_per_day

    def mark_executed(self) -> None:
        self.executed_today += 1


class UserManager:
    def __init__(self, users: Optional[Dict[str, UserQuota]] = None) -> None:
        self._users: Dict[str, UserQuota] = users or {}

    @staticmethod
    def from_dict(raw_users: Dict[str, Dict[str, int]]) -> "UserManager":
        users: Dict[str, UserQuota] = {}
        for username, info in raw_users.items():
            quota = int(info.get("quota", 0))
            executed = int(info.get("executed", 0))
            users[str(username)] = UserQuota(quota_per_day=quota, executed_today=executed)
        return UserManager(users)

    def ensure_user(self, username: str, default_quota: int = 0) -> UserQuota:
        if username not in self._users:
            self._users[username] = UserQuota(quota_per_day=int(default_quota))
        return self._users[username]

    def get(self, username: str) -> UserQuota:
        return self._users[username]

    def reset_daily(self, today: date) -> None:
        for user_quota in self._users.values():
            user_quota.reset_if_new_day(today)

