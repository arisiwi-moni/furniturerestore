# === Stage 7: Генерация идентификаторов ===
# Project: FurnitureRestore
def generate_unique_id(prefix, existing_ids):
    """Генерация уникального идентификатора с префиксом проекта и проверкой коллизий."""
    counter = 1
    candidate = None
    while candidate in existing_ids:
        candidate = f"{prefix}-{counter}"
        counter += 1
    return candidate


def generate_unique_id_with_suffix(prefix, existing_ids, base=None):
    """Генерация уникального идентификатора с префиксом и базой, проверка коллизий."""
    counter = 1
    candidate = None
    while candidate in existing_ids:
        if base is None:
            candidate = f"{prefix}-{counter}"
        else:
            candidate = f"{prefix}-{base}-{counter}"
        counter += 1
    return candidate


def is_unique_id_available(candidate, existing_ids):
    """Проверка доступности идентификатора без его резервирования."""
    return candidate not in existing_ids


class UniqueIdGenerator:
    """Генератор уникальных идентификаторов с фиксированным префиксом и проверкой коллизий."""

    def __init__(self, prefix, existing_ids=None):
        self.prefix = prefix
        self._existing_ids = set(existing_ids) if existing_ids is not None else set()

    def add(self, identifier):
        """Добавление идентификатора в множество уже занятых."""
        self._existing_ids.add(identifier)

    def generate(self, base=None):
        """Генерация нового уникального идентификатора с проверкой коллизий."""
        counter = 1
        candidate = None
        while candidate in self._existing_ids:
            if base is None:
                candidate = f"{self.prefix}-{counter}"
            else:
                candidate = f"{self.prefix}-{base}-{counter}"
            counter += 1
        return candidate

    def generate_if_available(self, base=None):
        """Генерация идентификатора, если он ещё не занят."""
        candidate = self.generate(base)
        if is_unique_id_available(candidate, self._existing_ids):
            self.add(candidate)
            return candidate
        return None

    def get_existing_ids(self):
        """Получение текущего множества занятых идентификаторов."""
        return set(self._existing_ids)

    def contains(self, identifier):
        """Проверка наличия идентификатора в множестве занятых."""
        return identifier in self._existing_ids

    def reset(self, existing_ids=None):
        """Сброс генератора с новым или пустым множеством идентификаторов."""
        self._existing_ids = set(existing_ids) if existing_ids is not None else set()
