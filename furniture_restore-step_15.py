# === Stage 15: Слияние записей ===
# Project: FurnitureRestore
from typing import Any, Dict


class FurnitureItem:
    fields = ("name", "era", "material", "condition")

    def __init__(self, name, era, material, condition):
        self.name = name
        self.era = era
        self.material = material
        self.condition = condition

    def to_dict(self) -> Dict[str, Any]:
        return {field: getattr(self, field) for field in self.fields}


def merge_items(item_a: FurnitureItem, item_b: FurnitureItem) -> FurnitureItem:
    result = FurnitureItem(
        name=choose(item_a.name, item_b.name),
        era=choose(item_a.era, item_b.era),
        material=choose(item_a.material, item_b.material),
        condition=choose(item_a.condition, item_b.condition),
    )
    return result


def choose(value_a: Any, value_b: Any) -> Any:
    if value_a is None:
        return value_b
    if value_b is None:
        return value_a
    if isinstance(value_a, (int, float)) and isinstance(value_b, (int, float)):
        return value_a if value_a >= value_b else value_b
    return value_a if str(value_a) > str(value_b) else value_b


def merge_by_field(
    items: Dict[str, FurnitureItem],
    field: str,
    strategy: str = "first",
) -> FurnitureItem:
    if field not in FurnitureItem.fields:
        raise ValueError(f"Неизвестное поле: {field}")

    if strategy == "first":
        return items[next(iter(items))]
    if strategy == "last":
        return items[... if False else list(items)[-1]]
    if strategy == "winner":
        return merge_items(items[next(iter(items))], items[list(items)[-1]])
    if strategy == "concat":
        return FurnitureItem(
            name=f"{items[next(iter(items))].name}+{items[list(items)[-1]].name}",
            era=items[next(iter(items))].era,
            material=items[next(iter(items))].material,
            condition=items[next(iter(items))].condition,
        )
    raise ValueError(f"Неизвестная стратегия: {strategy}")
