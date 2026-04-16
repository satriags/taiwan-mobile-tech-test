from __future__ import annotations

import logging
import time as time_mod
from collections import defaultdict
from datetime import datetime, time
from typing import Iterable, List, Optional, Sequence

from .executor import ExecutionResult, TaskExecutor
from .models import Task


logger = logging.getLogger(__name__)


class DailyScheduler:
    """
    Simple scheduler: every tick, executes tasks whose run_at matches current HH:MM.
    """

    def __init__(self, *, tasks: Sequence[Task], executor: TaskExecutor) -> None:
        self._tasks: List[Task] = list(tasks)
        self._executor = executor

    @staticmethod
    def _hhmm(now: datetime) -> time:
        return time(hour=now.hour, minute=now.minute)

    def due_tasks(self, *, now: Optional[datetime] = None) -> List[Task]:
        now = now or datetime.now()
        run_at = self._hhmm(now)
        return [task for task in self._tasks if task.run_at == run_at]

    def run_once(self, *, now: Optional[datetime] = None) -> List[ExecutionResult]:
        now = now or datetime.now()
        due = self.due_tasks(now=now)
        if not due:
            logger.debug("no_tasks_due at=%s", now.strftime("%H:%M"))
            return []

        results: List[ExecutionResult] = []
        for task in due:
            results.append(self._executor.execute(task, today=now.date()))
        return results

    def run_forever(self, *, poll_seconds: int = 10) -> None:
        last_minute: Optional[time] = None
        while True:
            now = datetime.now()
            minute = self._hhmm(now)
            if minute != last_minute:
                self.run_once(now=now)
                last_minute = minute
            time_mod.sleep(max(1, int(poll_seconds)))


def group_tasks_by_user(tasks: Iterable[Task]) -> dict[str, list[Task]]:
    grouped: dict[str, list[Task]] = defaultdict(list)
    for task in tasks:
        grouped[task.user].append(task)
    return dict(grouped)

