# Лабораторная работа №3. Программирование на Python

>Каталог позволяет добавлять, искать и удалять авиационные детали, а также сохранять и загружать данные в JSON.

---

## Клонирование

```bash
git clone https://github.com/KuzmichevDaniil/MAIProjectInPython3.git
cd MAIProjectInPython3
```

---

## Установка

Для запуска нужен Python 3.13.12 или новее.

```bash
pip install -e .
```

---

## Команды

Пример ниже рассчитан на пустой каталог.

```powershell
python -m aviation_parts_catalog addparts details.json
python -m aviation_parts_catalog addpart part003 --name "Уплотнительное кольцо" --category "Уплотнения" --year 2020 --material "Резина" --mass_g 15
python -m aviation_parts_catalog getpart part003
python -m aviation_parts_catalog findpart --name "Уплотнительное кольцо"
python -m aviation_parts_catalog findpart --category "Уплотнения"
python -m aviation_parts_catalog __len__
python -m aviation_parts_catalog __iter__
python -m aviation_parts_catalog __contains__ part003
python -m aviation_parts_catalog removepart part003
```

`addparts` добавляет детали из указанного файла. `findpart` принимает один флаг, `--name` или `--category`, и ищет полное совпадение без учёта регистра. `__len__` показывает количество деталей, `__iter__` выводит их, а `__contains__` проверяет наличие ID.

**Порядок итерации.** Каталог перебирает детали в порядке добавления. При повторном обходе без изменений порядок сохраняется.

---

## Хранение данных

CLI читает `aviapart.json` в текущей папке, если файл уже существует. После успешного добавления, импорта или удаления каталог сохраняется в этот файл.

Пример файла в формате версии 1.

```json
{
  "format_version": 1,
  "avia_parts": [
    {
      "id": "part001",
      "name": "Крепёжный кронштейн",
      "category": "Крепёж",
      "year": 2019,
      "material": "Алюминиевый сплав",
      "mass_g": 170
    }
  ]
}
```

ID деталей должны быть уникальными, масса указывается целым положительным числом в граммах. При импорте записи сначала проверяются во временной копии каталога. Если загрузка завершается ошибкой, исходный каталог сохраняет прежнее содержимое.

---

## Структура проекта

```text
MAIProjectInPython3/
  pyproject.toml
  README.md
  aviation_parts_catalog/
    __init__.py
    __main__.py
    catalog.py
    helper.py
    models.py
    parser_write_json.py
    errors.py
  tests/
    test_catalog.py
    test_models.py
```

---

## Проверка

```bash
python -m pytest
python -m ruff check .
python -m aviation_parts_catalog --help
```