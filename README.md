# Food order

This fork of [akshitamishraaa/food-order](https://github.com/akshitamishraaa/food-order) extends a C exercise with a Python CLI and automated tests. The [original C program](food.c) explores structs and console input. The [Python version](orders.py) adds checkout totals, input validation and SQLite storage with no third-party dependencies.

## Try it with Python 3

```sh
python orders.py
python orders.py "Cold coffee" 2
python orders.py Pizza 1
python -m unittest -v
```

The first command lists the menu. Two cold coffees cost INR 138. Each order gets a receipt number and stores the menu price at purchase time. Quantities must be whole numbers from 1 to 100. Use the exact dish names shown in the menu.

By default the database is `orders.sqlite3` in the working directory. For a temporary order use `python orders.py Pizza 1 --database ":memory:"`. The tests use separate in-memory databases.

## Scope

The Python version records the dish, quantity, unit price and timestamp. It collects no customer contact or payment information. There is no payment processing or delivery service.

The C file is retained as an early exercise. Its original input handling is limited to single words and lacks bounds checking. Use the Python version for the demo.
