import statistics
from typing import List, Dict


def mean(values: List[float]) -> float:
    return statistics.mean(values)


def median(values: List[float]) -> float:
    return statistics.median(values)


def count(values: List) -> int:
    return len(values)


def top_n(
    data: List[Dict], key_field: str, n: int = 5, reverse: bool = True
) -> List[Dict]:
    """Возвращает топ-N записей по значению поля."""
    valid_data = [d for d in data if d.get(key_field) is not None]
    return sorted(valid_data, key=lambda x: x[key_field], reverse=reverse)[:n]


def total_count(data: List) -> int:
    return len(data)
