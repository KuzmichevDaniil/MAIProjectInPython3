import json

import pytest

from aviation_parts_catalog.catalog import Catalog
from aviation_parts_catalog.errors import (
    CorruptedFile,
    DetailsMissing,
    DuplicateID,
    IncorrectMass,
    ObjectNotFound,
    UnsupportedFormatVersion,
)
from aviation_parts_catalog.models import AviationPart
from aviation_parts_catalog.parser_write_json import catalog_load, json_write


@pytest.fixture
def part():
    """Создаёт деталь для тестов"""
    return AviationPart("part001", "Крепёжный кронштейн", "Крепёж", 2019, "Металл", 260)


def test_create_empty_catalog():
    """Проверяет, что новый каталог пуст"""
    catalog = Catalog()

    assert catalog.__len__() == 0


def test_add_get_and_remove(part):
    """Проверяет добавление, получение и удаление детали"""
    catalog = Catalog()
    catalog.add(part)

    assert catalog.get(part.id) == part

    catalog.remove(part.id)
    assert part.id not in catalog

    with pytest.raises(ObjectNotFound):
        catalog.get(part.id)

    with pytest.raises(ObjectNotFound):
        catalog.remove(part.id)


def test_duplicate_id(part):
    """Проверяет, что повторный ID рейзится"""
    duplicate = AviationPart(
        part.id, "Уплотнительное кольцо", "Уплотнения", 2000, "Резина", 120
    )
    catalog = Catalog()
    catalog.add(part)

    with pytest.raises(DuplicateID):
        catalog.add(duplicate)


def test_iter(part):
    """Проверяет порядок добавления при двух обходах"""
    catalog = Catalog()
    part_second = AviationPart(
        "part002", "Крепёжный кронштейн", "Крепёж", 2019, "Металл", 260
    )

    catalog.add(part_second)
    catalog.add(part)

    assert list(catalog) == [part_second, part]
    assert list(catalog) == [part_second, part]


def test_find_by_name_or_category(part):
    """Проверяет поиск по имени и категории без учёта регистра"""
    catalog = Catalog()
    catalog.add(part)

    assert catalog.find_by_name("КреПЁжнЫй КРонШТейН") == [part]
    assert catalog.find_by_category("крЕПёЖ") == [part]


def test_find_empty_part(part):
    """Проверяет, что поиск без совпадений возвращает пустой список"""
    catalog = Catalog()
    catalog.add(part)

    assert catalog.find_by_name("Уплотнительно кольцо") == []
    assert catalog.find_by_category("Уплотнение") == []


def test_json_load_and_write(tmp_path, part):
    """Проверяет, что поля детали сохраняются при записи и загрузке JSON"""
    catalog = Catalog()
    catalog.add(part)
    file = tmp_path / "aviapart.json"

    json_write(catalog, file)

    catalog_copy = Catalog()
    catalog_load(catalog_copy, file)

    assert list(catalog_copy) == [part]


def test_load_is_atomic(tmp_path, part):
    """Проверяет, что ошибка во второй записи не меняет каталог"""
    catalog = Catalog()
    catalog.add(part)

    avia_part = {
        "id": "part002",
        "name": "Уплотнительное кольцо",
        "category": "Уплотнения",
        "year": 2000,
        "material": "Резина",
        "mass_g": 120,
    }

    invalid_avia_part = avia_part.copy()
    invalid_avia_part["mass_g"] = -100
    invalid_avia_part["id"] = "part003"

    data = {"format_version": 1, "avia_parts": [avia_part, invalid_avia_part]}

    file = tmp_path / "details.json"
    file.write_text(json.dumps(data), encoding="utf-8")

    with pytest.raises(IncorrectMass):
        catalog_load(catalog, file)

    assert list(catalog) == [part]
    assert "part002" not in catalog


def test_parts_empty(tmp_path):
    """Проверяет, что запись без полей считается повреждённой"""
    catalog = Catalog()

    file = tmp_path / "details.json"

    data = {"format_version": 1, "avia_parts": [{}]}

    file.write_text(json.dumps(data), encoding="utf-8")

    with pytest.raises(CorruptedFile):
        catalog_load(catalog, file)


def test_get_uses_id_index(part):
    """Проверяет хранение и получение детали по ID"""
    catalog = Catalog()
    catalog.add(part)

    assert catalog.aviapart[part.id] == part
    assert catalog.get(part.id) == part


def test_len_and_contains(part):
    """Проверяет размер каталога и наличие добавленной детали"""
    catalog = Catalog()
    catalog.add(part)

    assert catalog.__len__() == 1
    assert catalog.__contains__(part.id) == True


def test_load_invalid_json(tmp_path):
    """Проверяет обработку синтаксической ошибки в JSON"""
    catalog = Catalog()
    file = tmp_path / "details.json"
    file.write_text("{", encoding="utf-8")

    with pytest.raises(CorruptedFile):
        catalog_load(catalog, file)


def test_independent_search_result(part):
    """Проверяет, что очистка результатов поиска не меняет каталог"""
    catalog = Catalog()
    catalog.add(part)

    find_part_name = catalog.find_by_name("Крепёжный кронштейн")
    find_part_name.clear()

    assert catalog.find_by_name("Крепёжный кронштейн") == [part]

    find_part_category = catalog.find_by_category("Крепёж")
    find_part_category.clear()

    assert catalog.find_by_category("Крепёж") == [part]


def test_unknown_format_json(tmp_path):
    """Проверяет, что неизвестная версия JSON рейзится"""
    catalog = Catalog()
    file = tmp_path / "details.json"

    file.write_text('{"format_version": 2, "avia_parts": []}', encoding="utf-8")

    with pytest.raises(UnsupportedFormatVersion):
        catalog_load(catalog, file)


def test_load_json_with_details_missing(tmp_path):
    """Проверяет ошибку при отсутствии поля avia_parts"""
    catalog = Catalog()
    file = tmp_path / "details.json"

    file.write_text('{"format_version": 1}', encoding="utf-8")

    with pytest.raises(DetailsMissing):
        catalog_load(catalog, file)
