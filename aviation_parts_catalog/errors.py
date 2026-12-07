class CatalogError(Exception):
    """Ошибка каталога"""


class DuplicateID(CatalogError):
    """Деталь с таким ID уже есть в каталоге"""

    def __init__(self, id_part):
        super().__init__(f"Такая деталь уже существует {id_part}")


class ObjectNotFound(CatalogError):
    """Деталь с указанным ID не найдена"""

    def __init__(self):
        super().__init__("Такой детали не существует")


class FileNotFound(CatalogError):
    """Указанный файл не найден"""

    def __init__(self, file):
        super().__init__(f"Файл {file} не найден!")


class UnsupportedFormatVersion(CatalogError):
    """Версия формата JSON не поддерживается"""

    def __init__(self):
        super().__init__("Неподдерживаемая версия формата")


class VersionFormatIsMissing(CatalogError):
    """В JSON отсутствует поле format_version"""

    def __init__(self):
        super().__init__("Отсутсвует формат версии!")


class DetailsMissing(CatalogError):
    """В JSON отсутствует поле avia_parts"""

    def __init__(self):
        super().__init__("Детали отсутвуют!")


class CorruptedFile(CatalogError):
    """Файл содержит некорректный JSON или данные неверной структуры"""

    def __init__(self, file_name):
        super().__init__(f"Файл {file_name} поврежден!")


class InvalidPartError(CatalogError):
    """Ошибка проверки полей детали"""


class IncorrectID(InvalidPartError):
    """Недопустимый ID детали"""

    def __init__(self, error_id):
        super().__init__(f"{error_id}")


class IncorrectName(InvalidPartError):
    """Недопустимое название детали"""

    def __init__(self, error_name):
        super().__init__(f"{error_name}")


class IncorrectCategory(InvalidPartError):
    """Недопустимая категория детали"""

    def __init__(self, error_category):
        super().__init__(f"{error_category}")


class IncorrectYear(InvalidPartError):
    """Недопустимый год изготовления"""

    def __init__(self, error_year):
        super().__init__(f"{error_year}")


class IncorrectMaterial(InvalidPartError):
    """Недопустимое значение материала"""

    def __init__(self, error_material):
        super().__init__(f"{error_material}")


class IncorrectMass(InvalidPartError):
    """Недопустимая масса детали"""

    def __init__(self, error_mass):
        super().__init__(f"{error_mass}")
