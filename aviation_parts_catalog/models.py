import datetime
from dataclasses import dataclass

from aviation_parts_catalog.errors import (
    IncorrectCategory,
    IncorrectID,
    IncorrectMass,
    IncorrectMaterial,
    IncorrectName,
    IncorrectYear,
)


@dataclass(frozen=True)
class AviationPart:
    """Авиационная деталь"""

    id: str
    name: str
    category: str
    year: int
    material: str
    mass_g: int

    def __post_init__(self):
        """Валидация полей детали при создании"""
        if not isinstance(self.id, str) or not self.id.strip():
            raise IncorrectID("Неверная запись ID детали")
        elif not isinstance(self.name, str) or not self.name.strip():
            raise IncorrectName(f"Неверное название детали {self.name}")
        elif not isinstance(self.category, str) or not self.category.strip():
            raise IncorrectCategory(f"Неверная категория детали {self.category}")
        elif (
            type(self.year) is not int
            or self.year <= 0
            or self.year > datetime.datetime.now(tz=datetime.UTC).year
        ):
            raise IncorrectYear(f"Год детали указан неверно {self.year}")
        elif not isinstance(self.material, str) or not self.material.strip():
            raise IncorrectMaterial(f"Неверно указан материал детали {self.material}")
        elif type(self.mass_g) is not int or self.mass_g <= 0:
            raise IncorrectMass("Масса детали указана неверно")
