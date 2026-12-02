# === Stage 10: Поиск по нескольким словам ===
# Project: FurnitureRestore
def find_items_by_keywords(items, keywords):
    """Поиск предметов по нескольким ключевым словам с поддержкой исключений.

    Ключевые слова объединяются логическим И: предмет должен содержать все
    указанные слова (поиск нечувствителен к регистру и учитывает границы слов).
    Слова с префиксом '-' исключают предмет, содержащий соответствующее слово.
    """
    if not keywords:
        return list(items)

    normalized = [normalize(word) for word in keywords]
    exclude = [normalize(word) for word in keywords if word.startswith('-')]
    include = [normalize(word) for word in normalized if not word.startswith('-')]

    def normalize(word):
        word = word.strip()
        return word.lower()

    def contains_any(text, words):
        for term in words:
            if not term:
                continue
            pattern = r'\b' + re.escape(term) + r'\b'
            if not re.search(pattern, text, flags=re.IGNORECASE):
                return False
        return True

    results = []
    for item in items:
        fields = ' '.join(str(value) for value in item.get('fields', []))
        if exclude and contains_any(fields, exclude):
            continue
        if include and contains_any(fields, include):
            results.append(item)
    return results


def search_furniture(items, keywords):
    """Удобная обёртка для поиска по предметам мебели.

    Формат запроса: список слов или отрицаний, например:
    ['стул', 'дуб', '-кровать', 'эпоха:викторианская']
    """
    return find_items_by_keywords(items, keywords)


if __name__ == '__main__':
    sample = [
        {'name': 'Дубовый стул', 'era': 'викторианская', 'material': 'дуб', 'condition': 'хорошее'},
        {'name': 'Кровать из сосны', 'era': 'современная', 'material': 'сосна', 'condition': 'плохое'},
        {'name': 'Викторианский комод', 'era': 'викторианская', 'material': 'дуб', 'condition': 'среднее'},
    ]
    print(search_furniture(sample, ['стул', 'дуб']))
    print(search_furniture(sample, ['стул', '-дуб']))
    print(search_furniture(sample, ['эпоха:викторианская']))
    print(search_furniture(sample, ['-кровать', 'современная']))
