# === Stage 5: Удаление и восстановление ===
# Project: FurnitureRestore
from datetime import datetime


class FurnitureItem:
    def __init__(self, name, era, material, condition):
        self.name = name
        self.era = era
        self.material = material
        self.condition = condition
        self.deleted = False
        self.deleted_at = None

    def to_dict(self):
        return {
            "name": self.name,
            "era": self.era,
            "material": self.material,
            "condition": self.condition,
            "deleted": self.deleted,
            "deleted_at": self.deleted_at,
        }


class Trash:
    def __init__(self):
        self._items = []

    def delete_item(self, item):
        item.deleted = True
        item.deleted_at = datetime.now()
        self._items.append(item)

    def list_trash(self):
        return list(self._items)

    def restore_item(self, item):
        item.deleted = False
        item.deleted_at = None

    def clear_trash(self):
        self._items.clear()


def main():
    trash = Trash()

    chair = FurnitureItem("Стул", "XIX", "Дуб", "Потеряно")
    print("Перед удалением:", chair.name, chair.condition)

    trash.delete_item(chair)
    print("После удаления:", chair.name, "удалено:", chair.deleted_at)

    print("Корзина:", trash.list_trash())

    trash.restore_item(chair)
    print("После восстановления:", chair.name, "удалено:", chair.deleted)


if __name__ == "__main__":
    main()
