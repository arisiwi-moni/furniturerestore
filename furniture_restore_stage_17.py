# === Stage 17: Избранное ===
# Project: FurnitureRestore
import datetime


class Favorite:
    def __init__(self, item_name, marked_on=None):
        self.item_name = item_name
        self.marked_on = marked_on or datetime.date.today().isoformat()

    def __repr__(self):
        return f"Favorite(item_name={self.item_name!r}, marked_on={self.marked_on!r})"


class FurnitureRegistry:
    def __init__(self):
        self.favorites = []

    def add_favorite(self, item_name):
        if any(fav.item_name == item_name for fav in self.favorites):
            return False
        self.favorites.append(Favorite(item_name))
        return True

    def remove_favorite(self, item_name):
        for index, fav in enumerate(self.favorites):
            if fav.item_name == item_name:
                del self.favorites[index]
                return True
        return False

    def is_favorite(self, item_name):
        return any(fav.item_name == item_name for fav in self.favorites)

    def get_favorites(self):
        return list(self.favorites)

    def print_favorites(self):
        if not self.favorites:
            print("Список избранных пуст.")
            return
        print(f"Избранные предметы ({len(self.favorites)}):")
        for fav in self.favorites:
            print(f"  - {fav.item_name} (добавлено: {fav.marked_on})")


def demo():
    registry = FurnitureRegistry()
    registry.add_favorite("Кресло XIX века")
    registry.add_favorite("Стол из дуба")
    registry.add_favorite("Комод")
    print(f"Избранное добавлено: {len(registry.get_favorites())} предметов")
    registry.remove_favorite("Комод")
    print(f"После снятия пометки: {len(registry.get_favorites())} предметов")
    registry.print_favorites()


if __name__ == "__main__":
    demo()
