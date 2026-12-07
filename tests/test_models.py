import datetime

import pytest

from aviation_parts_catalog.errors import (
    IncorrectCategory,
    IncorrectID,
    IncorrectMass,
    IncorrectMaterial,
    IncorrectName,
    IncorrectYear,
)
from aviation_parts_catalog.models import AviationPart


def test_id_first():
    """Проверяет, что пустой ID рейзится"""
    with pytest.raises(IncorrectID):
        AviationPart("", "Крепёжный кронштейн", "Крепёж", 2019, "Металл", 260)


def test_id_second():
    """Проверяет, что числовой ID рейзится"""
    with pytest.raises(IncorrectID):
        AviationPart(123, "Крепёжный кронштейн", "Крепёж", 2019, "Металл", 260)


def test_name_first():
    """Проверяет, что название из пробелов рейзится"""
    with pytest.raises(IncorrectName):
        AviationPart("part001", "      ", "Крепёж", 2019, "Металл", 260)


def test_name_second():
    """Проверяет, что числовое название рейзится"""
    with pytest.raises(IncorrectName):
        AviationPart("part001", 5435433, "Крепёж", 2019, "Металл", 260)


def test_category_first():
    """Проверяет, что числовая категория рейзится"""
    with pytest.raises(IncorrectCategory):
        AviationPart("part001", "Крепёжный кронштейн", 1234, 2019, "Металл", 260)


def test_category_second():
    """Проверяет, что категория из пробелов рейзится"""
    with pytest.raises(IncorrectCategory):
        AviationPart("part001", "Крепёжный кронштейн", "    ", 2019, "Металл", 260)


def test_year_first():
    """Проверяет, что отрицательный год рейзится"""
    with pytest.raises(IncorrectYear):
        AviationPart("part001", "Крепёжный кронштейн", "Крепёж", -1000, "Металл", 260)


def test_year_second():
    """Проверяет, что год из будущего рейзится"""
    with pytest.raises(IncorrectYear):
        AviationPart(
            "part001",
            "Крепёжный кронштейн",
            "Крепёж",
            datetime.datetime.now(tz=datetime.UTC).year + 1,
            "Металл",
            260,
        )


def test_year_third():
    """Проверяет, что год в виде строки рейзится"""
    with pytest.raises(IncorrectYear):
        AviationPart("part001", "Крепёжный кронштейн", "Крепёж", "Год", "Металл", 260)


def test_material_first():
    """Проверяет, что материал из пробелов рейзится"""
    with pytest.raises(IncorrectMaterial):
        AviationPart("part001", "Крепёжный кронштейн", "Крепёж", 2019, "  ", 260)


def test_material_second():
    """Проверяет, что числовое значение материала рейзится"""
    with pytest.raises(IncorrectMaterial):
        AviationPart("part001", "Крепёжный кронштейн", "Крепёж", 2019, 67676767, 260)


def test_massg_first():
    """Проверяет, что масса в виде строки рейзится"""
    with pytest.raises(IncorrectMass):
        AviationPart(
            "part001", "Крепёжный кронштейн", "Крепёж", 2019, "Металл", "Масса"
        )


def test_massg_second():
    """Проверяет, что отрицательная масса рейзится"""
    with pytest.raises(IncorrectMass):
        AviationPart("part001", "Крепёжный кронштейн", "Крепёж", 2019, "Металл", -1223)


def test_massg_third():
    """Проверяет, что нулевая масса рейзится"""
    with pytest.raises(IncorrectMass):
        AviationPart("part001", "Крепёжный кронштейн", "Крепёж", 2019, "Металл", 0)


def test_create_part_valid():
    """Проверяет создание детали с корректными полями"""
    part = AviationPart("part001", "Крепёжный кронштейн", "Крепёж", 2019, "Металл", 120)

    assert part.id == "part001"
    assert part.name == "Крепёжный кронштейн"
    assert part.category == "Крепёж"
    assert part.year == 2019
    assert part.material == "Металл"
    assert part.mass_g == 120
