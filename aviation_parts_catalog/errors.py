class CatalogError(Exception):
  pass

class DuplicateID(CatalogError):
  def __init__(self, id_part):
    super().__init__(f"Такая деталь уже существует {id_part}")
    
class ObjectNotFound(CatalogError):
  def __init__(self):
    super().__init__(f"Такой детали не существует")
    
class FileNotFound(CatalogError):
  def __init__(self, file):
    super().__init__(f"Файл {file} не найден!")    
    
class UnsupportedFormatVersion(CatalogError):
  def __init__(self):
    super().__init__("Неподдерживаемая версия формата")
    
class VersionFormatIsMissing(CatalogError):
  def __init__(self):
    super().__init__("Отсутсвует формат версии!")

class DetailsMissing(CatalogError):
  def __init__(self):
    super().__init__("Детали отсутвуют!")
    
class CorruptedFile(CatalogError):
  def __init__(self, file_name):
    super().__init__(f"Файл {file_name} поврежден!")

class InvalidPartError(CatalogError):
  pass

class IncorrectID(InvalidPartError):
  def __init__(self, error_id):
    super().__init__(f"{error_id}")
    
class IncorrectName(InvalidPartError):
  def __init__(self, error_name):
    super().__init__(f"{error_name}")
    
class IncorrectCategory(InvalidPartError):
  def __init__(self, error_category):
    super().__init__(f"{error_category}")
    
class IncorrectYear(InvalidPartError):
  def __init__(self, error_year):
    super().__init__(f"{error_year}")
    
class IncorrectMaterial(InvalidPartError):
  def __init__(self, error_material):
    super().__init__(f"{error_material}")
    
class IncorrectMass(InvalidPartError):
  def __init__(self, error_mass):
    super().__init__(f"{error_mass}")
    
    