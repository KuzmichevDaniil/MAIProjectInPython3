from aviation_parts_catalog.errors import DuplicateID, InvalidPartError, ObjectNotFound
from aviation_parts_catalog.models import AviationPart


class Catalog:
    """Каталог авиационных деталей"""

    def __init__(self):
        """Создаёт пустой каталог"""
        self.aviapart = {}

    def add(self, part):
        """Добавляет деталь с уникальным ID"""
        if not isinstance(part, AviationPart):
            raise InvalidPartError("В каталог добавляется только авиационная деталь!!!")

        if part.id in self.aviapart:
            raise DuplicateID(part.id)

        self.aviapart[part.id] = part

    def get(self, part_id):
        """Возвращает деталь по ID"""
        if part_id not in self.aviapart:
            raise ObjectNotFound

        return self.aviapart[part_id]

    def remove(self, part_id):
        """Удаляет деталь по ID"""
        if part_id not in self.aviapart:
            raise ObjectNotFound

        self.aviapart.pop(part_id)

    def find_by_name(self, part_name):
        """Ищет детали по названию без учёта регистра"""
        return [
            part
            for part in self.aviapart.values()
            if part_name.lower() == part.name.lower()
        ]

    def find_by_category(self, part_category):
        """Ищет детали по категории без учёта регистра"""
        return [
            part
            for part in self.aviapart.values()
            if part_category.lower() == part.category.lower()
        ]

    def __len__(self):
        """Возвращает число деталей"""
        return len(self.aviapart)

    def __iter__(self):
        """Перебирает детали"""
        return iter(list(self.aviapart.values()))

    def __contains__(self, part_id):
        """Проверяет, есть ли деталь с указанным ID"""
        return part_id in self.aviapart
