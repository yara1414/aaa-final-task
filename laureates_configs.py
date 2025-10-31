from typing import Dict, List, Union, Callable, Any
from json_dict_processing import create_processor
from prizes_configs import CONFIG_PRIZE
from utils import process_year


# Определение типов для конфигурации
ConfigValue = Union[List[str], tuple[List[str], Callable]]
Config = Dict[str, ConfigValue]

# Конфигурация для людей-лауреатов
CONFIG_PERSON: Config = {
    "id": ["id"],
    "name": ["knownName", "en"],
    "gender": ["gender"],
    "birth_year": (["birth", "date"], process_year),
    "country_birth": ["birth", "place", "country", "en"],
    "country_now": ["birth", "place", "countryNow", "en"],
    "prizes_relevant": (
        ["nobelPrizes"],
        create_processor(CONFIG_PRIZE, list_processor=True),
    ),
}

# Конфигурация для организаций-лауреатов
CONFIG_ORG: Config = {
    "id": ["id"],
    "name": ["orgName", "en"],
    "founded_year": (["founded", "date"], process_year),
    "country_founded": ["founded", "place", "country", "en"],
    "country_now": ["founded", "place", "countryNow", "en"],
    "prizes_relevant": (
        ["nobelPrizes"],
        create_processor(CONFIG_PRIZE, list_processor=True),
    ),
}


def person_processor() -> Callable[[Dict[str, Any]], Dict[str, Any]]:
    """
    Создает процессор для обработки данных людей-лауреатов.
    """
    base_proc = create_processor(CONFIG_PERSON, list_processor=False)

    def wrapper(data: Dict[str, Any]) -> Dict[str, Any]:
        result = base_proc(data)
        result["type_"] = "person"
        return result

    return wrapper


def org_processor() -> Callable[[Dict[str, Any]], Dict[str, Any]]:
    """
    Создает процессор для обработки данных организаций-лауреатов.
    """
    base_proc = create_processor(CONFIG_ORG, list_processor=False)

    def wrapper(data: Dict[str, Any]) -> Dict[str, Any]:
        result = base_proc(data)
        result["type_"] = "organization"
        return result

    return wrapper
