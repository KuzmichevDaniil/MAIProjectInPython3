from aviation_parts_catalog.errors import (
  CorruptedFile,
  UnsupportedFormatVersion,
  VersionFormatIsMissing,
  DetailsMissing,
  FileNotFound,
)

from aviation_parts_catalog.catalog import Catalog
from aviation_parts_catalog.models import AviationPart

import json 

def read_json(file):
  with file.open(mode='r', encoding='utf-8') as fl:
    try:
      data = json.load(fl)
    except FileNotFoundError as err:
      raise FileNotFound
    except json.JSONDecodeError:
      raise CorruptedFile(file)
  
  if not isinstance(data, dict):
    raise CorruptedFile(file)
  
  if "format_version" not in data:
    raise VersionFormatIsMissing
  else:
    version = data["format_version"]
    if version != 1 or not (type(version) is int):
      raise UnsupportedFormatVersion
      
  if "items" not in data:
    raise DetailsMissing
  else:
    items = data["items"]
    if not isinstance(items, dict):
      raise CorruptedFile(file)
    else:
      for aviation_part in items:
        yield aviation_part

def catalog_loader(aviation_part):
  catalog = Catalog()
  
  for part_data in aviation_part:
    part = AviationPart(**part_data)
    #catalog.add(part)