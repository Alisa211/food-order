"""Local food orders with a CLI and a small SQLite repository."""
import argparse
import sqlite3
from contextlib import closing

MENU = {
    "Cold coffee": 69, "Pizza": 99, "Burger": 49, "French fries": 39,
    "Momos": 59, "Chat": 19, "Sushi": 199,
}


def place_order(db, dish, quantity):
    if dish not in MENU:
        raise ValueError("Choose a dish from the menu.")
    if type(quantity) is not int or not 1 <= quantity <= 100:
        raise ValueError("Quantity must be a whole number between 1 and 100.")
    with db:
        db.execute("""CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY, dish TEXT NOT NULL,
            quantity INTEGER NOT NULL CHECK(quantity BETWEEN 1 AND 100),
            unit_price INTEGER NOT NULL CHECK(unit_price > 0),
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")
        row = db.execute(
            "INSERT INTO orders(dish, quantity, unit_price) VALUES (?, ?, ?)",
            (dish, quantity, MENU[dish]),
        )
    return row.lastrowid, MENU[dish] * quantity


def main():
    parser = argparse.ArgumentParser(description="Record one local practice order.")
    parser.add_argument("dish", choices=MENU, nargs="?")
    parser.add_argument("quantity", type=int, nargs="?")
    parser.add_argument("--database", default="orders.sqlite3")
    args = parser.parse_args()
    if args.dish is None:
        for dish, price in MENU.items():
            print(f"{dish}: INR {price}")
        return
    try:
        with closing(sqlite3.connect(args.database)) as db:
            order, total = place_order(db, args.dish, args.quantity)
    except ValueError as error:
        parser.error(str(error))
    print(f"Order #{order} | {args.quantity} x {args.dish} | INR {total}")


if __name__ == "__main__":
    main()
