# Отчёты по макроэкономическим данным

Скрипт читает CSV-файлы с данными по странам и выводит отчёты в консоль. Формат CSV: `country,year,gdp,gdp_growth,inflation,unemployment,population,continent`.

## Запуск

```bash
cd macro_report
pip install -r requirements.txt
python main.py --files dataset1.csv dataset2.csv --report average-gdp
```

Параметры:
- `--files` — один или несколько путей к CSV-файлам;
- `--report` — тип отчёта (сейчас доступен `average-gdp`).

Отчёт `average-gdp` считает среднее ВВП по странам по всем переданным файлам и выводит таблицу, отсортированную по убыванию ВВП. Пример вывода (фрагмент):

```
+----+----------------+----------+
|    | country        | gdp      |
+====+================+==========+
| 1  | United States  | 23923.67 |
| 2  | China          | 17810.33 |
...
```

## Тесты

```bash
cd macro_report
pip install -r requirements-dev.txt
pytest tests -v
pytest tests --cov=. --cov-report=term-missing
```

## Как добавить новый отчёт

1. В каталоге `reports/` создайте модуль (например, `unemployment_change.py`) с функцией `run_<name>(rows: list[dict]) -> str`, возвращающей строку таблицы для вывода в консоль.
2. В `reports/__init__.py` импортируйте функцию и зарегистрируйте в словаре `_REPORTS`: `"unemployment-change": run_unemployment_change`.
3. После этого скрипт можно вызывать с `--report unemployment-change`.

Формат входных данных один и тот же для всех отчётов (колонки не меняются).
