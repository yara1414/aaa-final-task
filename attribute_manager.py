from typing import List, Dict, Callable, Any


def add_attribute(
    data: List[Dict], attr_name: str, func: Callable[[Dict], Any]
) -> List[Dict]:
    """Добавляет новое поле в каждый словарь, вычисляемое функцией func."""
    new_data = []
    for record in data:
        new_record = record.copy()
        new_record[attr_name] = func(record)
        new_data.append(new_record)
    return new_data
