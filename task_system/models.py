from __future__ import annotations

from dataclasses import dataclass, field
from datetime import time
from typing import Any, Mapping


@dataclass(frozen=True, slots=True)
class Task:
    user: str
    run_at: time
    action: str
    target: str
    params: Mapping[str, Any] = field(default_factory=dict)

    @staticmethod
    def from_dict(raw: Mapping[str, Any]) -> "Task":
        user = str(raw["user"])
        action = str(raw["action"])
        target = str(raw["target"])

        raw_time = raw.get("time") or raw.get("run_at")
        if raw_time is None:
            raise KeyError("Task is missing required key: 'time' (HH:MM) or 'run_at'")
        if isinstance(raw_time, time):
            run_at = raw_time
        else:
            hour_str, minute_str = str(raw_time).split(":", 1)
            run_at = time(hour=int(hour_str), minute=int(minute_str))

        params = raw.get("params") or {}
        if not isinstance(params, Mapping):
            raise TypeError("Task 'params' must be a mapping/dict")

        return Task(user=user, run_at=run_at, action=action, target=target, params=params)

