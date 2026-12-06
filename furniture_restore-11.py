# === Stage 11: Теги ===
# Project: FurnitureRestore
from typing import Dict, List, Optional

TAG_KEY = "tags"

def add_tag(item: dict, tag: str) -> None:
    if not isinstance(item.get(TAG_KEY), list):
        item[TAG_KEY] = []
    if tag not in item[TAG_KEY]:
        item[TAG_KEY].append(tag)


def remove_tag(item: dict, tag: str) -> bool:
    tags = item.get(TAG_KEY)
    if not isinstance(tags, list):
        return False
    if tag in tags:
        tags.remove(tag)
        return True
    return False


def has_tag(item: dict, tag: str) -> bool:
    return tag in item.get(TAG_KEY, [])


def find_by_tag(items: List[dict], tag: str) -> List[dict]:
    result: List[dict] = []
    for item in items:
        if has_tag(item, tag):
            result.append(item)
    return result


def all_tags(items: List[dict]) -> List[str]:
    tag_set: Dict[str, None] = {}
    for item in items:
        for tag in item.get(TAG_KEY, []):
            tag_set[tag] = None
    return sorted(tag_set.keys())
