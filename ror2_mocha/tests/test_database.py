import csv
import sqlite3
import unittest
from database_manager import DB, list_items, get_item


class CatalogueTests(unittest.TestCase):

    def test_scope(self):
        rows = list_items()
        self.assertEqual(len(rows), 25)

        with (DB.parent / 'items.csv').open(encoding='utf-8', newline='') as source:
            expected = {r['slug'] for r in csv.DictReader(source)}

        self.assertEqual({r['slug'] for r in rows}, expected)
        self.assertEqual(set(rows[0].keys()), {
            'id',
            'slug',
            'name',
            'category',
            'effect',
            'stacking',
            'stack_type'
        })
        self.assertEqual(len({r['slug'] for r in rows}), 25)

    def test_category(self):
        for category in CATEGORIES:
            rows = list_items(category=category)
            self.assertTrue(rows)
            self.assertTrue(all(r['category'] == category for r in rows))

    def test_sort(self):
        names = [r['name'] for r in list_items()]
        self.assertEqual(names, sorted(names, key=str.casefold))

    def test_combined(self):
        rows = list_items(category='Healing', sort='za')
        names = [r['name'] for r in rows]

        self.assertTrue(rows)
        self.assertTrue(all(r['category'] == 'Healing' for r in rows))
        self.assertEqual(names, sorted(names, key=str.casefold, reverse=True))

    def test_safe_input(self):
        self.assertIsNone(get_item("' OR 1=1 --"))

    def test_detail(self):
        for r in list_items():
            self.assertEqual(get_item(r['slug'])['name'], r['name'])

        self.assertIsNone(get_item('missing'))

    def test_constraints(self):
        with sqlite3.connect(DB) as db:
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute(
                    "UPDATE items SET category = 'Invalid' WHERE id = 1"
                )

            with self.assertRaises(sqlite3.IntegrityError):
                db.execute(
                    "UPDATE items SET stack_type = 'Invalid' WHERE id = 1"
                )


if __name__ == '__main__':
    unittest.main()