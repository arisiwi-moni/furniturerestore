# === Stage 8: Фильтрация записей ===
# Project: FurnitureRestore
from datetime import datetime

import re

def parse_era(text):
    """Нормализует строку эпохи к базовому ключу для сравнения."""
    if text is None:
        return None
    normalized = re.sub(r"\s+", " ", str(text)).strip().lower()
    return normalized

def normalize_year(value):
    """Преобразует год или диапазон в (начало, конец) для сравнения дат."""
    if value is None:
        return None, None
    text = str(value).strip()
    if "-" in text and not re.match(r"^\d{1,4}$", text):
        start, _, end = text.partition("-")
        start = start.strip()
        end = end.strip()
    else:
        start = text
        end = text
    start_year = int(start)
    end_year = int(end) if end else start_year
    return start_year, end_year

def matches_era(item, query):
    """Фиксирует совпадение предмета с запросом по эпохе (строковое)."""
    if query is None or query == "":
        return True
    item_era = parse_era(getattr(item, "era", None))
    query_era = parse_era(query)
    if item_era is None or query_era is None:
        return False
    return query_era in item_era

def matches_year_range(item, start, end):
    """Фиксирует попадание предмета в заданный диапазон дат (год/диапазон)."""
    if start is None and end is None:
        return True
    item_start, item_end = normalize_year(getattr(item, "era", None))
    if item_start is None:
        return False
    if start is not None and item_end is not None and item_end < start:
        return False
    if end is not None and item_start is not None and item_start > end:
        return False
    return True

def filter_items_by_era(items, era=None, year_start=None, year_end=None):
    """Фильтрует список предметов по эпохе и/или диапазону дат."""
    filtered = []
    for item in items:
        if not matches_era(item, era):
            continue
        if not matches_year_range(item, year_start, year_end):
            continue
        filtered.append(item)
    return filtered

def parse_items(lines):
    """Собирает список предметов из строковых записей."""
    items = []
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [part.strip() for part in line.split(",")]
        if len(parts) < 3:
            continue
        item = {
            "name": parts[0],
            "era": parts[1],
            "material": parts[2],
            "condition": parts[3] if len(parts) > 3 else "unknown",
        }
        items.append(item)
    return items

if __name__ == "__main__":
    sample = [
        "Кресло, Викторианская, Дерево, Хорошее",
        "Стол, Средневековый, Дуб, Плохое",
        "Стул, XX век, Пластик, Отличное",
        "Шкаф, Средневековый, Массив, Среднее",
    ]
    items = parse_items(sample)
    print("Все предметы:")
    for item in items:
        print(f"  {item['name']} | {item['era']} | {item['material']}")
    print("Покажем предметы Средневековья:")
    for item in filter_items_by_era(items, era="Средневековый"):
        print(f"  {item['name']} | {item['era']}")
    print("Покажем предметы с датой 1200-1500:")
    for item in filter_items_by_era(items, year_start=1200, year_end=1500):
        print(f"  {item['name']} | {item['era']}")
    print("Покажем предметы Средневековья в диапазоне 1300-1500:")
    for item in filter_items_by_era(items, era="Средневековый", year_start=1300, year_end=1500):
        print(f"  {item['name']} | {item['era']}")
