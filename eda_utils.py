from typing import Dict, List, Any


def count_missing_values(data: List[Dict[str, Any]]) -> Dict[str, int]:
    """
    Подсчитывает количество пропущенных значений для каждого поля.
    """
    missing = {}
    if not data:
        return missing

    all_keys = set()
    for record in data:
        all_keys.update(record.keys())

    # Считаем пропуски
    for key in all_keys:
        missing[key] = sum(
            1 for record in data if key not in record or record[key] is None
        )

    return missing


def analyze_id_field(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Анализирует поле id в датасете. Возвращает минимальный и максимальный id,
    список дубликатов и пропуски в последовательности.
    """
    ids = [int(record["id"]) for record in data if "id" in record]
    if not ids:
        return {
            "min_id": None,
            "max_id": None,
            "duplicate_ids": [],
            "gaps": []
        }

    sorted_ids = sorted(ids)
    duplicates = [id_ for id_ in sorted_ids if sorted_ids.count(id_) > 1]

    # Находим пропуски в последовательности
    gaps = []
    for i in range(len(sorted_ids) - 1):
        if sorted_ids[i + 1] - sorted_ids[i] > 1:
            gaps.append((sorted_ids[i], sorted_ids[i + 1]))

    return {
        "min_id": min(ids),
        "max_id": max(ids),
        "duplicate_ids": list(set(duplicates)),
        "gaps": gaps,
    }


def get_award_years(laureate: Dict[str, Any]) -> List[int]:
    """
    Возвращает список годов получения премий для лауреата.
    """
    if "prizes_relevant" not in laureate:
        return []

    return [
        prize["award_year"]
        for prize in laureate["prizes_relevant"]
        if "award_year" in prize
    ]
