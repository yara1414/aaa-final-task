from typing import Any, Callable, Dict, List, Optional, Union, Tuple, Sequence


def extract_nested_value(
    obj: Any,
    keys: Sequence[Union[str, int]]
) -> Optional[Any]:
    """
    Извлекает значение из вложенной структуры данных по цепочке ключей.
    """
    cur = obj
    for k in keys:
        if cur is None:
            return None
        # dict access
        if isinstance(cur, dict):
            if k in cur:
                cur = cur[k]
                continue
            try:
                k_int = int(k)
            except Exception:
                k_int = None
            if k_int is not None and k_int in cur:
                cur = cur[k_int]
                continue
            return None

        # list/tuple access
        if isinstance(cur, (list, tuple)):
            try:
                idx = k if isinstance(k, int) else int(k)
            except Exception:
                return None
            if idx < 0 or idx >= len(cur):
                return None
            cur = cur[idx]
            continue
        return None
    return cur


def process_dictionary_with_config(
    dictionary: Dict[str, Any],
    config: Dict[str, Union[List[str], Tuple[List[str], Callable]]],
) -> Dict[str, Any]:
    """
    Обрабатывает словарь согласно конфигурации.
    """
    result = {}
    for attr_name, spec in config.items():
        if isinstance(spec, list):
            value = extract_nested_value(dictionary, spec)
        elif isinstance(spec, tuple) and len(spec) == 2:
            path, func = spec
            raw_value = extract_nested_value(dictionary, path)
            value = func(raw_value) if raw_value is not None else None
        else:
            raise ValueError(
                f"Invalid config spec for attribute "
                f"'{attr_name}': {spec}"
            )
        result[attr_name] = value
    return result


def process_list_of_dicts_with_config(
    list_of_dicts: List[Dict[str, Any]],
    config: Dict[str, Union[List[str], Tuple[List[str], Callable]]],
) -> List[Dict[str, Any]]:
    """
    Обрабатывает список словарей согласно конфигурации.
    """
    return [process_dictionary_with_config(d, config) for d in list_of_dicts]


def create_processor(
    config: Dict,
    list_processor: bool = False
) -> Callable:
    """
    Создает функцию-обработчик с предзагруженной конфигурацией.
    """

    def process(
        data: dict[str, Any] | list[dict[str, Any]]
    ) -> dict[str, Any] | list[dict[str, Any]]:
        if list_processor:
            return process_list_of_dicts_with_config(
                data,  # type: ignore
                config
            )
        return process_dictionary_with_config(data, config)  # type: ignore

    return process
