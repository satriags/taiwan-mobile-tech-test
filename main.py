from __future__ import annotations

import logging
from datetime import datetime

from task_system.actions import default_registry
from task_system.executor import TaskExecutor
from task_system.models import Task
from task_system.scheduler import DailyScheduler
from task_system.users import UserManager


def _configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )


def build_demo_scheduler(*, now: datetime) -> DailyScheduler:
    users = {
        "alice": {"quota": 3, "executed": 0},
        "bob": {"quota": 5, "executed": 0},
    }

    # Use the current HH:MM so you can run the demo immediately.
    hhmm = now.strftime("%H:%M")
    raw_tasks = [
        {"user": "alice", "time": hhmm, "action": "sync", "target": "/data/x", "params": {"dry_run": True}},
        {"user": "bob", "time": hhmm, "action": "backup", "target": "/srv/y", "params": {"compress": "zstd"}},
        {"user": "alice", "time": hhmm, "action": "delete", "target": "/tmp/z", "params": {"recursive": False}},
    ]

    tasks = [Task.from_dict(t) for t in raw_tasks]
    executor = TaskExecutor(users=UserManager.from_dict(users), actions=default_registry())
    return DailyScheduler(tasks=tasks, executor=executor)


def main() -> None:
    _configure_logging()
    now = datetime.now()
    scheduler = build_demo_scheduler(now=now)
    scheduler.run_once(now=now)


if __name__ == "__main__":
    main()

