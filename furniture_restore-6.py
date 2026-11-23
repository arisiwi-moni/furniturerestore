# === Stage 6: Связанная сущность ===
# Project: FurnitureRestore
from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class Stage:
    name: str
    item_id: int
    description: str = ""
    estimated_cost: float = 0.0


class StageManager:
    def __init__(self):
        self._stages: List[Stage] = []
        self._by_item: Dict[int, List[Stage]] = {}

    def add_stage(self, name: str, item_id: int,
                  description: str = "", estimated_cost: float = 0.0) -> Stage:
        stage = Stage(name, item_id, description, estimated_cost)
        self._stages.append(stage)
        self._by_item.setdefault(item_id, []).append(stage)
        return stage

    def get_stages_for_item(self, item_id: int) -> List[Stage]:
        return self._by_item.get(item_id, [])
