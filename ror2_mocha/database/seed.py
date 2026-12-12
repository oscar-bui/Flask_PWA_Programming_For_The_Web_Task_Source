"""Rebuild the items table from the CSV, replacing its existing schema and rows."""
import csv
from pathlib import Path
import sqlite3

folder = Path(__file__).resolve().parent
with (folder / 'items.csv').open(encoding='utf-8', newline='') as source:
    rows = list(csv.DictReader(source))

with sqlite3.connect(folder / 'data_source.db') as db:
    # Recreate the table so changes to schema.sql also take effect.
    # Keep the rebuild in one transaction in case an insert fails.
    db.executescript('BEGIN;\nDROP TABLE IF EXISTS items;\n' +
                     (folder / 'schema.sql').read_text(encoding='utf-8'))
    db.executemany('''INSERT INTO items (slug, name, category, effect, stacking, stack_type)
                    VALUES (:slug, :name, :category, :effect, :stacking, :stack_type)''', rows)
print(f'Loaded {len(rows)} items.')
