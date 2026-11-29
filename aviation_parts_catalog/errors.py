class CatalogError(Exception):
  pass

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
    
    