# === Stage 4: Редактирование записей ===
# Project: FurnitureRestore
from datetime import datetime


class FieldError(Exception):
    def __init__(self, field, message):
        self.field = field
        self.message = message
        super().__init__(message)


class ItemEntity:
    ALLOWED_FIELDS = ("name", "era", "material", "condition")

    def __init__(self, item_id, name, era, material, condition):
        self.item_id = item_id
        self.name = name
        self.era = era
        self.material = material
        self.condition = condition

    def update_field(self, field, value):
        if field not in self.ALLOWED_FIELDS:
            raise FieldError(field, "Поле '{}' недоступно для редактирования".format(field))
        setattr(self, field, value)
        return self

    def to_dict(self):
        return {
            "item_id": self.item_id,
            "name": self.name,
            "era": self.era,
            "material": self.material,
            "condition": self.condition,
        }


def find_item(items, item_id):
    for item in items:
        if item.item_id == item_id:
            return item
    return None


def apply_edit(items, item_id, field, value):
    item = find_item(items, item_id)
    if item is None:
        raise FieldError("item_id", "Предмет с идентификатором '{}' не найден".format(item_id))
    item.update_field(field, value)
    return item.to_dict()


if __name__ == "__main__":
    sample_items = [
        ItemEntity(1, "Стол", "XVIII век", "Дуб", "Потёртости"),
        ItemEntity(2, "Кресло", "XX век", "Массив", "Сломана ножка"),
    ]

    try:
        result = apply_edit(sample_items, 1, "name", "Старинный стол")
        print("Обновлено:", result)
        result = apply_edit(sample_items, 1, "era", "XIX век")
        print("Обновлено:", result)
        result = apply_edit(sample_items, 1, "color", "красный")
        print("Результат:", result)
    except FieldError as error:
        print("Ошибка:", error)
    except KeyError as error:
        print("Ошибка:", error)
