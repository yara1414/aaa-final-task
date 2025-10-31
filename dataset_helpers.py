from typing import List, Dict, Any, Callable, Tuple
from itertools import groupby
from operator import itemgetter


def filter_where(
    data: List[Dict],
    condition: Callable[[Dict], bool]
) -> List[Dict]:
    """Аналог SQL WHERE: фильтрует записи по условию."""
    return [record for record in data if condition(record)]


def group_by_attributes(
    data: List[Dict],
    keys: List[str]
) -> Dict[Tuple, List[Dict]]:
    """Группирует данные по комбинации значений указанных ключей."""
    # Сортируем по ключам для корректной работы groupby
    sorted_data = sorted(data, key=itemgetter(*keys))
    groups = {}
    for k, g in groupby(sorted_data, key=itemgetter(*keys)):
        if not isinstance(k, tuple):
            k = (k,)
        groups[k] = list(g)
    return groups


def apply_aggregation(
    data: List[Dict],
    group_keys: List[str],
    value_key: str,
    agg_func: Callable[[List], Any],
) -> Dict[Tuple, Any]:
    """Применяет агрегацию к сгруппированным данным."""
    groups = group_by_attributes(data, group_keys)
    result = {}
    for key, group in groups.items():
        values = [
            item[value_key]
            for item in group
            if item.get(value_key) is not None
            ]
        if values:
            result[key] = agg_func(values)
    return result
