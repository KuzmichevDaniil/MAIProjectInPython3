import argparse

def main():
  parser = argparse.ArgumentParser(prog='aviationparts_catalog')
  subparsers = parser.add_subparsers(dest = 'command', required=True)
  
  add_part = subparsers.add_parser("addpart", help = 'Добавить деталь')
  add_part.add_argument('ID_part', help = 'ID детали')
  add_part.add_argument('--name', help='Название детали', required=True)
  add_part.add_argument('--category', help='Категория детали', required=True)
  add_part.add_argument('--year', help='Год изготовления детали', required=True, type=int)
  add_part.add_argument('--material', help='Материал детали', required=True)
  add_part.add_argument('--mass_g', help='Масса детали в граммах', required=True, type=int)
  
  get_part = subparsers.add_parser('getpart', help='Получить деталь по ID')
  get_part.add_argument('ID_part', help = 'ID детали')
  
  remove_part = subparsers.add_parser('removepart', help='Вернуть деталь по ID')
  remove_part.add_argument('ID_part', help='ID детали')
  
  find = subparsers.add_parser('findpart', help='Найти детали по категории')
  find_part = find.add_mutually_exclusive_group(required=True)
  find_part.add_argument('--category', help = 'Категория детали')
  find_part.add_argument('--name', help='Название детали')
  
  catalog_length = subparsers.add_parser('list', help="Весь каталог авиационных деталей")
  
  args = parser.parse_args()
  
  
  

if __name__ == "__main__":
  main()