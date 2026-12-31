# === Stage 21: Просмотр истории ===
# Project: FurnitureRestore
def show_item_history(item):
    """Компактный просмотр истории одной записи «предмет»."""
    if not item:
        print("Запись не найдена.")
        return

    print(f"Предмет: {item.get('название', 'без названия')}")
    print(f"Эпоха: {item.get('эпоха', 'неизвестна')}")
    print(f"Материал: {item.get('материал', 'неизвестен')}")
    print(f"Состояние: {item.get('состояние', 'не указано')}")

    history = item.get('история', [])
    if not history:
        print("История: пусто.")
        return

    print("Этапы реставрации:")
    for step in history:
        print(f"  - Этап: {step.get('этап', 'без названия')}")
        print(f"    Материалы: {step.get('материалы', 'без материалов')}")
        print(f"    Затраты: {step.get('затраты', 'без данных')}")

    total = sum(
        step.get('затраты', 0) for step in history
        if isinstance(step.get('затраты'), (int, float))
    )
    print(f"Итого затрат: {total}")


def print_history_compact(item):
    """Альтернативный компактный вывод для строки."""
    line = f"{item.get('название', 'предмет')} | {item.get('эпоха', '')} | {item.get('материал', '')} | {item.get('состояние', '')}"
    print(line)


def build_history_view(item, compact=False):
    """Фабрика для построения компактного представления истории."""
    if compact or not item:
        return print_history_compact(item)
    return show_item_history(item)


if __name__ == "__main__":
    example = {
        "название": "Стул викторианский",
        "эпоха": "XIX век",
        "материал": "дуб",
        "состояние": "среднее",
        "история": [
            {"этап": "Демонтаж", "материалы": ["инструменты"], "затраты": 0},
            {"этап": "Шлифовка", "материалы": ["наждачная бумага"], "затраты": 1500},
            {"этап": "Лакирование", "материалы": ["лак", "краска"], "затраты": 3200},
        ],
    }
    build_history_view(example)
