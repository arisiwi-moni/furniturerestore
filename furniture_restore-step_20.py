# === Stage 20: История изменений ===
# Project: FurnitureRestore
class Change:
    def __init__(self, changed_at, description):
        self.changed_at = changed_at
        self.description = description

    def __str__(self):
        return f"{self.changed_at}: {self.description}"


class FurnitureItem:
    def __init__(self, name, epoch, material, condition):
        self.name = name
        self.epoch = epoch
        self.material = material
        self.condition = condition
        self._changes = []

    def add_change(self, changed_at, description):
        self._changes.append(Change(changed_at, description))

    def get_changes(self):
        return list(self._changes)

    def show_history(self):
        if not self._changes:
            print("История изменений пуста.")
            return
        print(f"История изменений предмета «{self.name}»:")
        for change in self._changes:
            print("  " + str(change))

    def __str__(self):
        return (
            f"Предмет: {self.name}, эпоха: {self.epoch}, "
            f"материал: {self.material}, состояние: {self.condition}"
        )


if __name__ == "__main__":
    item = FurnitureItem("Стол", "XVIII век", "дуб", "среднее")
    item.add_change("2024-05-01", "Обнаружен предмет")
    item.add_change("2024-05-10", "Снят старый лак")
    item.add_change("2024-05-20", "Нанесена грунтовка")
    print(item)
    item.show_history()
