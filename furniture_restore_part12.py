# === Stage 12: Постраничный вывод ===
# Project: FurnitureRestore
import math
from typing import List, Tuple


def paginate(items: List, page: int, page_size: int) -> Tuple[List, int]:
    page = max(1, page)
    if page_size <= 0:
        page_size = 1
    total_pages = math.ceil(len(items) / page_size)
    page_size = min(page_size, max(1, total_pages))
    start = (page - 1) * page_size
    end = start + page_size
    return items[start:end], total_pages


def page_info(items: List, page: int, page_size: int) -> dict:
    current, total_pages = paginate(items, page, page_size)
    total = len(items)
    return {
        "page": page,
        "page_size": page_size,
        "total_items": total,
        "total_pages": total_pages,
        "has_next": page < total_pages,
        "has_prev": page > 1,
    }
