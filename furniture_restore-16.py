# === Stage 16: Массовое обновление ===
# Project: FurnitureRestore
from dataclasses import dataclass, field
from typing import List, Dict, Callable, Optional


@dataclass
class FurnitureItem:
    name: str
    era: str
    material: str
    condition: str


def preview_changes(
    items: List[FurnitureItem],
    predicate: Callable[[FurnitureItem], bool],
    apply_fn: Callable[[FurnitureItem], None],
) -> List[Dict[str, object]]:
    """Возвращает список изменений до применения."""
    changes: List[Dict[str, object]] = []
    for item in items:
        if predicate(item):
            before = dict(item.__dict__)
            apply_fn(item)
            after = dict(item.__dict__)
            changes.append({"name": item.name, "before": before, "after": after})
    return changes


def apply_changes(items: List[FurnitureItem], predicate: Callable[[FurnitureItem], bool], apply_fn: Callable[[FurnitureItem], None]) -> List[Dict[str, object]]:
    """Применяет изменения к предметам по условию."""
    for item in items:
        if predicate(item):
            apply_fn(item)
    return []


def filter_by_condition(items: List[FurnitureItem], condition: str) -> List[FurnitureItem]:
    return [item for item in items if item.condition == condition]


def filter_by_material(items: List[FurnitureItem], material: str) -> List[FurnitureItem]:
    return [item for item in items if item.material == material]


def filter_by_era(items: List[FurnitureItem], era: str) -> List[FurnitureItem]:
    return [item for item in items if item.era == era]


def combine_filters(*filters: Callable[[FurnitureItem], bool]) -> Callable[[FurnitureItem], bool]:
    def combined(item: FurnitureItem) -> bool:
        return all(f(item) for f in filters)
    return combined


def set_condition(item: FurnitureItem, value: str) -> None:
    item.condition = value


def set_era(item: FurnitureItem, value: str) -> None:
    item.era = value


def set_material(item: FurnitureItem, value: str) -> None:
    item.material = value


def format_preview(changes: List[Dict[str, object]]) -> str:
    lines: List[str] = []
    for change in changes:
        lines.append(
            f"  {change['name']}: "
            f"{change['before']['condition']} -> {change['after']['condition']}"
        )
    return "\n".join(lines)


def format_preview_table(changes: List[Dict[str, object]]) -> str:
    header = f"{'Название':<20} {'Состояние (до)':<20} {'Состояние (после)':<20}"
    lines = [header, "-" * len(header)]
    for change in changes:
        lines.append(
            f"{change['name']:<20} "
            f"{change['before']['condition']:<20} "
            f"{change['after']['condition']:<20}"
        )
    return "\n".join(lines)


def select_items(
    items: List[FurnitureItem],
    predicate: Callable[[FurnitureItem], bool],
) -> List[FurnitureItem]:
    return [item for item in items if predicate(item)]


def build_preview(
    items: List[FurnitureItem],
    predicate: Callable[[FurnitureItem], bool],
    apply_fn: Callable[[FurnitureItem], None],
) -> List[Dict[str, object]]:
    return preview_changes(items, predicate, apply_fn)


if __name__ == "__main__":
    sample: List[FurnitureItem] = [
        FurnitureItem("Стул", "XVIII", "Дерево", "Хорошее"),
        FurnitureItem("Стол", "XIX", "Металл", "Плохое"),
        FurnitureItem("Шкаф", "XX", "Дерево", "Отличное"),
        FurnitureItem("Кресло", "XVII", "Дерево", "Плохое"),
    ]

    condition = "Плохое"
    target = filter_by_condition(sample, condition)
    selected = select_items(sample, lambda item: item.condition == condition)

    def mark_for_repair(item: FurnitureItem) -> None:
        item.condition = "Требует реставрации"

    changes = build_preview(selected, lambda item: item.condition == condition, mark_for_repair)
    print(format_preview_table(changes))
