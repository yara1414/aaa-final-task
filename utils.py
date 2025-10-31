from typing import Optional


def process_year(year_string: str) -> Optional[int]:
    """
    Извлекает год из строки даты YYYY-MM-DD
    """
    if not year_string:
        return None
    return int(year_string.split("-")[0])
