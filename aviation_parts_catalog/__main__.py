import argparse
import sys
from pathlib import Path

from aviation_parts_catalog.catalog import Catalog
from aviation_parts_catalog.errors import CatalogError, ObjectNotFound
from aviation_parts_catalog.helper import table_help
from aviation_parts_catalog.models import AviationPart
from aviation_parts_catalog.parser_write_json import catalog_load, json_write


def main():
    """
    Выполняет команду для работы с каталогом деталей.
    Читает аргументы командной строки и загружает каталог из
    aviapart.json, если файл существует. После успешного добавления или
    удаления деталей сохраняет каталог в тот же файл.
    """
    parser = argparse.ArgumentParser(prog="aviationparts_catalog")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_part = subparsers.add_parser("addpart", help="Добавить деталь")
    add_part.add_argument("ID_part", help="ID детали")
    add_part.add_argument("--name", dest="name", help="Название детали", required=True)
    add_part.add_argument(
        "--category", dest="category", help="Категория детали", required=True
    )
    add_part.add_argument(
        "--year", dest="year", help="Год изготовления детали", required=True, type=int
    )
    add_part.add_argument(
        "--material", dest="material", help="Материал детали", required=True
    )
    add_part.add_argument(
        "--mass_g", dest="massg", help="Масса детали в граммах", required=True, type=int
    )

    add_part_by_json = subparsers.add_parser(
        "addparts", help="Добавить несколько деталей по json файлу"
    )
    add_part_by_json.add_argument("JSON", help="Файл json", type=Path)

    get_part = subparsers.add_parser("getpart", help="Получить деталь по ID")
    get_part.add_argument("ID_part", help="ID детали")

    remove_part = subparsers.add_parser("removepart", help="Удалить деталь по ID")
    remove_part.add_argument("ID_part", help="ID детали")

    find = subparsers.add_parser(
        "findpart", help="Найти детали по категории и названию"
    )
    find_part = find.add_mutually_exclusive_group(required=True)
    find_part.add_argument("--category", dest="category", help="Категория детали")
    find_part.add_argument("--name", dest="name", help="Название детали")

    subparsers.add_parser("__len__", help="Длина каталога авиационных деталей")
    subparsers.add_parser("__iter__", help="Весь каталог авиационных деталей")

    catalog_contains = subparsers.add_parser(
        "__contains__", help="Есть ли в каталоге деталь"
    )
    catalog_contains.add_argument("ID_part", help="ID детали")

    if "--help" in sys.argv[1] or "--h" in sys.argv[1]:
        table_help()
        sys.exit(0)

    args = parser.parse_args()

    file_json = Path("aviapart.json")
    catalog = Catalog()

    try:
        if file_json.exists():
            catalog_load(catalog, file_json)

        if args.command == "addparts":
            catalog_load(catalog, args.JSON)
            json_write(catalog, file_json)

        elif args.command == "addpart":
            part = AviationPart(
                args.ID_part,
                args.name,
                args.category,
                args.year,
                args.material,
                args.massg,
            )

            catalog.add(part)
            json_write(catalog, file_json)

        elif args.command == "getpart":
            id_part = args.ID_part
            print(catalog.get(id_part))

        elif args.command == "removepart":
            id_part = args.ID_part
            catalog.remove(id_part)
            json_write(catalog, file_json)
            print(f"Деталь {id_part} успешно удалена")

        elif args.command == "findpart":
            category_part = args.category
            name_part = args.name
            if category_part:
                parts = catalog.find_by_category(category_part)
            elif name_part:
                parts = catalog.find_by_name(name_part)

            if parts:
                for part in parts:
                    print(part)
            else:
                raise ObjectNotFound

        elif args.command == "__len__":
            print(catalog.__len__())

        elif args.command == "__iter__":
            for part in catalog:
                print(part)

        elif args.command == "__contains__":
            id_part = args.ID_part
            print(catalog.__contains__(id_part))

    except CatalogError as err:
        print(err, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
