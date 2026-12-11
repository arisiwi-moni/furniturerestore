# === Stage 13: Быстрые фильтры ===
# Project: FurnitureRestore
from datetime import datetime, timedelta


def _today():
    return datetime.now().date()


def _week_ago():
    return _today() - timedelta(days=7)


def filter_objects(objects, mode="all"):
    """Быстрые фильтры для записей предмета по дате этапа.

    modes:
        "today"     - объекты, у которых есть этап, завершённый сегодня
        "this_week" - объекты, у которых есть этап на этой неделе
        "overdue"   - объекты, у которых есть этап, просроченный на сегодня
        "all"       - все объекты (значение по умолчанию)
    """
    if mode == "today":
        return [o for o in objects if _has_stage_today(o, _today())]
    if mode == "this_week":
        return [o for o in objects if _has_stage_this_week(o, _week_ago())]
    if mode == "overdue":
        return [o for o in objects if _has_stage_overdue(o, _today())]
    return list(objects)


def _stage_dates(object_):
    return [s["date"] for s in object_.get("stages", []) if s.get("date")]


def _has_stage_today(object_, date):
    return any(d == date for d in _stage_dates(object_))


def _has_stage_this_week(object_, start):
    end = start + timedelta(days=7)
    return any(start <= d < end for d in _stage_dates(object_))


def _has_stage_overdue(object_, date):
    return any(d < date for d in _stage_dates(object_))


if __name__ == "__main__":
    demo_objects = [
        {"name": "Стул", "stages": [{"date": "2025-07-10"}]},
        {"name": "Стол", "stages": [{"date": "2025-07-05"}]},
        {"name": "Комод", "stages": [{"date": "2025-06-20"}]},
        {"name": "Лампа", "stages": [{"date": "2025-07-10"}]},
    ]
    print("сегодня:", [o["name"] for o in filter_objects(demo_objects, "today")])
    print("на этой неделе:", [o["name"] for o in filter_objects(demo_objects, "this_week")])
    print("просроченные:", [o["name"] for o in filter_objects(demo_objects, "overdue")])
