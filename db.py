"""Підключення до бази.

SQLite — для розробки на комп'ютері. На безкоштовному Render файл бази
зникає після перезапуску, тому до етапу 9 обираємо постійну базу.
"""
import sqlite3
from contextlib import closing

from flask import current_app, g

from database.models import SCHEMA


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE_PATH"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(_exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(app):
    with closing(sqlite3.connect(app.config["DATABASE_PATH"])) as conn:
        conn.executescript(SCHEMA)
        conn.commit()
    app.teardown_appcontext(close_db)
