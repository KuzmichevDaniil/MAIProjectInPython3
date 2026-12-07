from rich.console import Console
from rich.padding import Padding
from rich.panel import Panel
from rich.table import Table

# Создаем главный объект управления терминалом
console = Console()

# Создаем словарь, где храним всю информацию про наши команды.
commands = {
    "addpart ID": {
        "desc": "Добавляет одну деталь в каталог",
        "flags": {
            "--name NAME": "Название детали",
            "--category CATEGORY": "Категория детали",
            "--year YEAR": "Год изготовления детали",
            "--material MATERIAL": "Материал детали",
            "--mass_g MASS": "Масса детали в граммах",
        },
    },
    "addparts JSON": {
        "desc": "Добавляет детали из указанного JSON-файла",
        "flags": {"—": "—"},
    },
    "getpart ID": {
        "desc": "Показывает деталь по ID",
        "flags": {"—": "—"},
    },
    "removepart ID": {
        "desc": "Удаляет деталь по ID",
        "flags": {"—": "—"},
    },
    "findpart": {
        "desc": "Ищет детали по названию или категории. (Указывать один флаг!!!)",
        "flags": {
            "--name NAME": "Поиск по названию",
            "--category CATEGORY": "Поиск по категории",
        },
    },
    "__len__": {
        "desc": "Показывает количество деталей",
        "flags": {"—": "—"},
    },
    "__iter__": {
        "desc": "Показывает детали в порядке добавления",
        "flags": {"—": "—"},
    },
    "__contains__ ID": {
        "desc": "Проверяет, есть ли деталь с указанным ID",
        "flags": {"—": "—"},
    },
    "—": {
        "desc": "Справка по командам",
        "flags": {
            "--help": "Показывает доступные команды",
        },
    },
}


def padding_add(text):
    """Добавляем тексту в таблице отступ снизу"""
    return Padding(text, (0, 0, 1, 0))


def table_help():
    """
    Выводит таблицу команд каталога и их флагов.
    Описание команды показывается в первой строке, остальные
    флаги выводятся отдельными строками.
    """
    table = Table(
        title=padding_add("[bold green]СПИСОК ДОСТУПНЫХ КОМАНД[/bold green]"),
        title_style="bold",
        show_lines=True,
        box=None,
    )

    table.add_column(padding_add("Команда"), style="green bold", width=30)
    table.add_column(padding_add("Описание"), style="white bold", width=30)
    table.add_column(padding_add("Флаг"), style="green bold", width=30)
    table.add_column(padding_add("Описание"), style="white bold", width=30)

    for cmd, inf in commands.items():
        for index, (flags_cmd, flags_desc) in enumerate(inf["flags"].items()):
            if index == 0:
                table.add_row(
                    cmd, padding_add(inf["desc"]), flags_cmd, padding_add(flags_desc)
                )
            else:
                table.add_row("", "", flags_cmd, padding_add(flags_desc))

    console.print(Panel(table, border_style="white", expand=False))
