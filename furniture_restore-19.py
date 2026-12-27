# === Stage 19: Смена статуса ===
# Project: FurnitureRestore
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List, Optional


class Status(str, Enum):
    """Статус предмета реставрации."""

    NEW = "new"
    IN_PROGRESS = "in_progress"
    DONE = "done"
    ARCHIVED = "archived"


@dataclass
class TransitionLog:
    """Запись о переходе статуса предмета."""

    from_status: Status
    to_status: Status
    reason: str
    timestamp: datetime = field(default_factory=datetime.now)


# Допустимые переходы между статусами.
_TRANSITIONS = {
    Status.NEW: (Status.IN_PROGRESS, "Начато реставрацию"),
    Status.IN_PROGRESS: (
        Status.DONE,
        "Реставрация завершена",
    ),
    Status.IN_PROGRESS: (
        Status.NEW,
        "Вернули в работу",
    ),
    Status.DONE: (
        Status.ARCHIVED,
        "Отправили в архив",
    ),
    Status.ARCHIVED: (
        Status.IN_PROGRESS,
        "Возобновили работу",
    ),
}


@dataclass
class FurnitureItem:
    """Предмет мебели, проходящий реставрацию."""

    name: str
    era: str
    material: str
    status: Status = Status.NEW
    transitions: List[TransitionLog] = field(default_factory=list)

    def can_transition_to(self, target: Status) -> bool:
        """Проверяет, допустим ли переход в указанный статус."""

        return target in _TRANSITIONS.get(self.status, ())


def change_status(item: FurnitureItem, target: Status, reason: str) -> Optional[TransitionLog]:
    """Меняет статус предмета с проверкой допустимости перехода.

    Возвращает запись о переходе при успехе, иначе None.
    """

    if not item.can_transition_to(target):
        return None

    log = TransitionLog(
        from_status=item.status,
        to_status=target,
        reason=reason,
        timestamp=datetime.now(),
    )
    item.status = target
    item.transitions.append(log)
    return log


if __name__ == "__main__":
    chair = FurnitureItem(
        name="Стул",
        era="XVIII век",
        material="Дерево",
        status=Status.NEW,
    )

    change_status(chair, Status.IN_PROGRESS, "Разборка и осмотр")

    chair2 = FurnitureItem(
        name="Стол",
        era="XIX век",
        material="Массив",
        status=Status.NEW,
    )

    change_status(chair2, Status.DONE, "Ранний переход недопустим")
