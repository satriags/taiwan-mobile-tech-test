from __future__ import annotations

import unittest
from datetime import date, datetime, time

from task_system.actions import ActionRegistry
from task_system.executor import TaskExecutor
from task_system.models import Task
from task_system.scheduler import DailyScheduler
from task_system.users import UserManager, UserQuota


class NoopAction:
    def __init__(self) -> None:
        self.calls: list[tuple[str, dict]] = []

    def execute(self, *, target: str, params: dict) -> None:  # type: ignore[override]
        self.calls.append((target, dict(params)))


class TaskSystemTests(unittest.TestCase):
    def test_quota_blocks_execution(self) -> None:
        users = UserManager({"alice": UserQuota(quota_per_day=1, executed_today=0, last_reset=None)})
        registry = ActionRegistry()
        noop = NoopAction()
        registry.register("sync", noop)  # type: ignore[arg-type]

        executor = TaskExecutor(users=users, actions=registry)
        task = Task(user="alice", run_at=time(12, 0), action="sync", target="/x", params={})

        r1 = executor.execute(task, today=date(2026, 4, 16))
        r2 = executor.execute(task, today=date(2026, 4, 16))

        self.assertEqual(r1.status, "executed")
        self.assertEqual(r2.status, "skipped_quota")
        self.assertEqual(len(noop.calls), 1)

    def test_scheduler_runs_multiple_tasks_same_minute(self) -> None:
        users = UserManager.from_dict({"alice": {"quota": 10, "executed": 0}})
        registry = ActionRegistry()
        noop = NoopAction()
        registry.register("sync", noop)  # type: ignore[arg-type]

        executor = TaskExecutor(users=users, actions=registry)
        tasks = [
            Task.from_dict({"user": "alice", "time": "12:00", "action": "sync", "target": "/a", "params": {}}),
            Task.from_dict({"user": "alice", "time": "12:00", "action": "sync", "target": "/b", "params": {"k": "v"}}),
        ]
        scheduler = DailyScheduler(tasks=tasks, executor=executor)

        results = scheduler.run_once(now=datetime(2026, 4, 16, 12, 0, 30))
        self.assertEqual([r.status for r in results], ["executed", "executed"])
        self.assertEqual([c[0] for c in noop.calls], ["/a", "/b"])


if __name__ == "__main__":
    unittest.main()

