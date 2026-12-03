import argparse
from pathlib import Path
from aviation_parts_catalog.parser_write_json import read_json, catalog_loader
from aviation_parts_catalog.errors import CatalogError
from aviation_parts_catalog.models import AviationPart
from aviation_parts_catalog.catalog import Catalog

import sys
def main():
  parser = argparse.ArgumentParser(prog='aviationparts_catalog')
  subparsers = parser.add_subparsers(dest = 'command', required=True)
  
  add_part = subparsers.add_parser("addpart", help = 'Добавить деталь')
  add_part.add_argument('ID_part', help = 'ID детали')
  add_part.add_argument('--name', dest='name', help='Название детали', required=True)
  add_part.add_argument('--category', dest='category', help='Категория детали', required=True)
  add_part.add_argument('--year', dest='year', help='Год изготовления детали', required=True, type=int)
  add_part.add_argument('--material', dest='material', help='Материал детали', required=True)
  add_part.add_argument('--mass_g', dest='massg', help='Масса детали в граммах', required=True, type=int)
  
  add_part_by_json = subparsers.add_parser("addparts", help='Добавить несколько деталей по json файлу')
  add_part_by_json.add_argument('JSON', help='Файл json', type = Path)
  
  get_part = subparsers.add_parser('getpart', help='Получить деталь по ID')
  get_part.add_argument('ID_part', help = 'ID детали')
  
  remove_part = subparsers.add_parser('removepart', help='Удалить деталь по ID')
  remove_part.add_argument('ID_part', help='ID детали')
  
  find = subparsers.add_parser('findpart', help='Найти детали по категории и названию')
  find_part = find.add_mutually_exclusive_group(required=True)
  find_part.add_argument('--category', dest='category', help = 'Категория детали')
  find_part.add_argument('--name', dest='name', help='Название детали')
  
  subparsers.add_parser('__len__', help="Длина каталога авиационных деталей")
  subparsers.add_parser('__iter__', help="Весь каталог авиационных деталей")
  
  catalog_contains = subparsers.add_parser('__contains__', help="Есть ли в каталоге деталь")
  catalog_contains.add_argument('ID_part', help='ID детали')
  
  args = parser.parse_args()
  
  catalog = Catalog()
  
  if args.command == 'addparts':
    try:
      file = args.JSON
      catalog_loader(read_json(file))
    except CatalogError as err:
      print(err, file=sys.stderr)
      sys.exit(1)
  
  elif args.command == 'addpart':
    part = AviationPart(
      args.ID_part,
      args.name,
      args.category,
      args.year,
      args.material,
      args.massg
    )
    
    catalog.add(part)
    
  elif args.command == '__iter__':
    print(catalog.__iter__())
    
    
if __name__ == "__main__":
  main()