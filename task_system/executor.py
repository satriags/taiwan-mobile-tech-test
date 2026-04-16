from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import date
from typing import Optional

from .actions import ActionRegistry
from .models import Task
from .users import UserManager


logger = logging.getLogger(__name__)


@dataclass(slots=True)
class ExecutionResult:
    task: Task
    status: str  # "executed" | "skipped_quota" | "failed"
    message: str = ""


class TaskExecutor:
    def __init__(self, *, users: UserManager, actions: ActionRegistry) -> None:
        self._users = users
        self._actions = actions

    def execute(self, task: Task, *, today: Optional[date] = None) -> ExecutionResult:
        today = today or date.today()
        self._users.reset_daily(today)

        user_quota = self._users.ensure_user(task.user)
        if not user_quota.can_execute():
            logger.warning("quota_exceeded user=%s quota=%s executed=%s", task.user, user_quota.quota_per_day, user_quota.executed_today)
            return ExecutionResult(task=task, status="skipped_quota", message="quota exceeded")

        action = self._actions.resolve(task.action)
        try:
            logger.info("task_start user=%s action=%s target=%s", task.user, task.action, task.target)
            action.execute(target=task.target, params=task.params)
            user_quota.mark_executed()
            logger.info("task_done user=%s action=%s target=%s", task.user, task.action, task.target)
            return ExecutionResult(task=task, status="executed")
        except Exception as exc:  # noqa: BLE001 - intended for boundary logging
            logger.exception("task_failed user=%s action=%s target=%s err=%s", task.user, task.action, task.target, exc)
            return ExecutionResult(task=task, status="failed", message=str(exc))

