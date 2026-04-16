from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from typing import Any, Mapping


logger = logging.getLogger(__name__)


class ActionStrategy(ABC):
    @abstractmethod
    def execute(self, *, target: str, params: Mapping[str, Any]) -> None: ...


class SyncAction(ActionStrategy):
    def execute(self, *, target: str, params: Mapping[str, Any]) -> None:
        logger.info("sync target=%s params=%s", target, dict(params))


class BackupAction(ActionStrategy):
    def execute(self, *, target: str, params: Mapping[str, Any]) -> None:
        logger.info("backup target=%s params=%s", target, dict(params))


class DeleteAction(ActionStrategy):
    def execute(self, *, target: str, params: Mapping[str, Any]) -> None:
        logger.info("delete target=%s params=%s", target, dict(params))


class UnknownAction(ActionStrategy):
    def __init__(self, name: str) -> None:
        self._name = name

    def execute(self, *, target: str, params: Mapping[str, Any]) -> None:
        logger.warning("unknown_action name=%s target=%s params=%s", self._name, target, dict(params))


class ActionRegistry:
    def __init__(self) -> None:
        self._actions: dict[str, ActionStrategy] = {}

    def register(self, name: str, action: ActionStrategy) -> None:
        self._actions[str(name)] = action

    def resolve(self, name: str) -> ActionStrategy:
        return self._actions.get(name, UnknownAction(name))


def default_registry() -> ActionRegistry:
    registry = ActionRegistry()
    registry.register("sync", SyncAction())
    registry.register("backup", BackupAction())
    registry.register("delete", DeleteAction())
    return registry

