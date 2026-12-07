import json

from aviation_parts_catalog.catalog import Catalog
from aviation_parts_catalog.errors import (
    CorruptedFile,
    DetailsMissing,
    FileNotFound,
    UnsupportedFormatVersion,
    VersionFormatIsMissing,
)
from aviation_parts_catalog.models import AviationPart


def read_json(file):
    """Читает записи о деталях из JSON"""
    try:
        with file.open(mode="r", encoding="utf-8") as fl:
            try:
                data = json.load(fl)
            except json.JSONDecodeError:
                raise CorruptedFile(file)
    except FileNotFoundError:
        raise FileNotFound(file)

    if not isinstance(data, dict):
        raise CorruptedFile(file)

    if "format_version" not in data:
        raise VersionFormatIsMissing
    else:
        version = data["format_version"]
        if version != 1 or not (type(version) is int):
            raise UnsupportedFormatVersion

    if "avia_parts" not in data:
        raise DetailsMissing
    else:
        details = data["avia_parts"]
        if not isinstance(details, list):
            raise CorruptedFile(file)
        else:
            yield from details


def catalog_load(catalog, file):
    """Добавляет детали в каталог после проверки всего файла"""
    catalog_copy = Catalog()
    catalog_copy.aviapart = catalog.aviapart.copy()

    aviation_parts = read_json(file)
    for avia_part in aviation_parts:
        try:
            part = AviationPart(**avia_part)
        except TypeError:
            raise CorruptedFile(file)

        catalog_copy.add(part)

    catalog.aviapart = catalog_copy.aviapart


def json_write(catalog, file_name):
    """Сохраняет каталог в JSON"""
    data = {
        "format_version": 1,
        "avia_parts": [
            {
                "id": part.id,
                "name": part.name,
                "category": part.category,
                "year": part.year,
                "material": part.material,
                "mass_g": part.mass_g,
            }
            for part in catalog
        ],
    }

    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
