# === Stage 9: Текстовый поиск ===
# Project: FurnitureRestore
import re


def highlight_matches(text, needles):
    """Подсвечивает все совпадения с needle в строке text.

    Совпадения ищутся без учёта регистра. Строка возвращается
    с совпадениями, оформленными в HTML-тегах <mark>.
    """
    if text is None:
        return ""
    if not isinstance(text, str):
        text = str(text)

    if not needles:
        return text

    # Собираем все искомые слова в единый регулярный шаблон.
    # \b на границах слов, (?i) делает совпадения регистронезависимыми.
    pattern = re.compile(r"(?i)(?:" + "|".join(re.escape(n) for n in needles) + r")")

    def repl(match):
        return "<mark>" + match.group(0) + "</mark>"

    return pattern.sub(repl, text)


def search_items(items, query):
    """Ищет предметы по текстовым полям без учёта регистра.

    Ищет в полях: название, эпоха, материал, состояние.
    Возвращает строку с результатами и подсветкой совпадений.
    """
    if not query:
        return "Введите запрос для поиска."

    query = query.strip()
    needles = re.split(r"\s+", query)
    needles = [n for n in needles if n]

    lines = []
    for item in items:
        fields = [
            item.get("название", ""),
            item.get("эпоха", ""),
            item.get("материал", ""),
            item.get("состояние", ""),
        ]
        joined = " ".join(fields)
        highlighted = highlight_matches(joined, needles)
        lines.append(highlighted)

    if not lines:
        return "Ничего не найдено по запросу: " + query

    return "Найдено предметов:\n" + "\n".join(lines)
