from aviation_parts_catalog.errors import (
  CorruptedFile,
  UnsupportedFormatVersion,
  VersionFormatIsMissing,
  FileNotFound,
)

import json

def read_json(file):
  try:
    with file.open(mode='r', encoding='utf-8') as fl:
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
    raise CorruptedFile(file)
  else:
    items = data["avia_parts"]
    if not isinstance(items, list):
      raise CorruptedFile(file)
    else:
      for aviation_part in items:
        yield aviation_part
    
def json_write(catalog, file_name):
  data = {
    'format_version': 1,
    'avia_parts': [{
      "id": part.id,
      "name": part.name,
      "category": part.category,
      "year": part.year,
      "material": part.material,
      "mass_g": part.mass_g,
    } for part in catalog]}
  
  with open(file_name, 'w', encoding='utf-8') as file:
    json.dump(data, file, indent=4, ensure_ascii=False)