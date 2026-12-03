from aviation_parts_catalog.errors import (
  DuplicateID,
  ObjectNotFound
)

from aviation_parts_catalog.models import AviationPart

class Catalog:
  def __init__(self):
    self.aviapart = {}
    
  def add(self, part):
    if part.id in self.aviapart:
      raise DuplicateID(part.id)
    
    self.aviapart[part.id] = part
    
  def get(self, part_id):
    if part_id not in self.aviapart:
      raise ObjectNotFound
    
    return self.aviapart[part_id]
  
  def remove(self, part_id):
    if part_id not in self.aviapart:
      raise ObjectNotFound
    
    self.aviapart.pop(part_id)
    
  def find_by_name(self, part_name):
    try:
      return [part for part in self.aviapart.values() if part_name.lower() == part.name.lower()]
    except:
      raise ObjectNotFound
    
  def find_by_category(self, part_category):
    try:
      return [part for part in self.aviapart.values() if part_category.lower() == part.category.lower()]
    except:
      raise ObjectNotFound
  
  def __len__(self):
    return len(self.aviapart)
  
  def __iter__(self):
    return iter(list(self.aviapart.values()))
  
  def __contains__(self, part_id):
    return part_id in self.aviapart