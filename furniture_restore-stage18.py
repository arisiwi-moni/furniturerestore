# === Stage 18: Статусы записей ===
# Project: FurnitureRestore
"""
Модуль FurnitureRestore: статусы жизненного цикла предмета мебели
и таблица допустимых переходов между ними.

Статусы отражают состояние предмета до начала реставрации и
возможные промежуточные состояния в процессе работы.
"""

from enum import Enum, auto


class LifeCycleStatus(Enum):
    """
    Статусы жизненного цикла предмета.

    Порядок значений соответствует типичной хронологии:
    предмет существует -> приходит к мастеру -> проходит этапы ->
    снова в эксплуатации или уходит в архив/утилизацию.
    """

    IN_USE = auto()          # предмет активно используется владельцем
    DAMAGED = auto()         # предмет повреждён, требуется реставрация
    ACCEPTED = auto()        # мастер принял предмет в работу
    INSPECTED = auto()       # предмет осмотрен, составлен дефектный акт
    PLANNED = auto()         # выбраны этапы и материалы, составлен план
    RESTORING = auto()       # предмет находится в процессе реставрации
    REPAIRED = auto()        # реставрация завершена, предмет готов
    IN_STORAGE = auto()      # готовый предмет отложен до передачи
    DELIVERED = auto()       # предмет передан владельцу
    DISCARDED = auto()       # предмет признан невосстановимым и утилизирован
    ARCHIVED = auto()        # предмет сохранён как исторический экземпляр


# Словарь допустимых переходов между статусами.
# Ключ — статус-источник, значение — список допустимых статусов-целей.
ALLOWED_TRANSITIONS = {
    LifeCycleStatus.IN_USE: [LifeCycleStatus.DAMAGED],
    LifeCycleStatus.DAMAGED: [LifeCycleStatus.ACCEPTED, LifeCycleStatus.DISCARDED],
    LifeCycleStatus.ACCEPTED: [LifeCycleStatus.INSPECTED],
    LifeCycleStatus.INSPECTED: [LifeCycleStatus.PLANNED, LifeCycleStatus.DISCARDED],
    LifeCycleStatus.PLANNED: [LifeCycleStatus.RESTORING],
    LifeCycleStatus.RESTORING: [LifeCycleStatus.REPAIRED],
    LifeCycleStatus.REPAIRED: [LifeCycleStatus.IN_STORAGE],
    LifeCycleStatus.IN_STORAGE: [LifeCycleStatus.DELIVERED, LifeCycleStatus.ARCHIVED],
    LifeCycleStatus.DELIVERED: [LifeCycleStatus.IN_USE],
    LifeCycleStatus.ARCHIVED: [LifeCycleStatus.IN_STORAGE],
    LifeCycleStatus.DISCARDED: set(),
}
