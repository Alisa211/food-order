import sqlite3
import unittest

from orders import place_order


class OrderTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)

    def test_multi_word_dish_and_total(self):
        self.assertEqual(place_order(self.db, "Cold coffee", 2), (1, 138))
        row = self.db.execute("SELECT dish, quantity, unit_price FROM orders").fetchone()
        self.assertEqual(row, ("Cold coffee", 2, 69))

    def test_distinct_receipts(self):
        place_order(self.db, "Pizza", 1)
        self.assertEqual(place_order(self.db, "French fries", 3), (2, 117))

    def test_reject_unknown_dish(self):
        with self.assertRaises(ValueError):
            place_order(self.db, "Tea", 1)

    def test_invalid_quantities_never_insert(self):
        place_order(self.db, "Sushi", 1)
        for amount in (0, -1, 101, 1.5, True, None):
            with self.subTest(amount=amount), self.assertRaises(ValueError):
                place_order(self.db, "Momos", amount)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM orders").fetchone()[0], 1)
