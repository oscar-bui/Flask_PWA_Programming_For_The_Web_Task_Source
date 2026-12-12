from pathlib import Path
import sqlite3

DB = Path(__file__).parent / 'database' / 'data_source.db'


def list_items():
    query = 'SELECT * FROM items ORDER BY name COLLATE NOCASE ASC'

    with sqlite3.connect(DB) as connection:
        connection.row_factory = sqlite3.Row
        return connection.execute(query).fetchall()


def get_item(slug):
    with sqlite3.connect(DB) as connection:
        connection.row_factory = sqlite3.Row
        return connection.execute(
            'SELECT * FROM items WHERE slug = ?',
            (slug,)
        ).fetchone()