# === Stage 14: Поиск дубликатов ===
# Project: FurnitureRestore
def normalize_name(name):
    return " ".join(name.strip().lower().split())


def normalize_era(era):
    return " ".join(era.strip().lower().split())


def normalize_material(material):
    return " ".join(material.strip().lower().split())


def normalize_condition(condition):
    return " ".join(condition.strip().lower().split())


def normalize_item(item):
    return (
        normalize_name(getattr(item, "name", ""))
        + "|"
        + normalize_era(getattr(item, "era", ""))
        + "|"
        + normalize_material(getattr(item, "material", ""))
        + "|"
        + normalize_condition(getattr(item, "condition", ""))
    )


def find_duplicates(items):
    seen = {}
    duplicates = []
    for item in items:
        key = normalize_item(item)
        if key in seen:
            duplicates.append((seen[key], item, key))
        else:
            seen[key] = item
    return duplicates


if __name__ == "__main__":
    table = [
        ("Стул", "XVIII век", "Дуб", "Хорошее"),
        ("Стол", "XVIII век", "Сосна", "Плохое"),
        ("Стул", "XVIII век", "Дуб", "Среднее"),
        ("Стол", "XVIII век", "Сосна", "Плохое"),
        ("Кресло", "XIX век", "Берёза", "Отличное"),
    ]

    items = [
        type("Item", (), {"name": n, "era": e, "material": m, "condition": c})
        for n, e, m, c in table
    ]

    dupes = find_duplicates(items)
    for a, b, key in dupes:
        print("Дубликаты:", a, "и", b, "=>", key)
