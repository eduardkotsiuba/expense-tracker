import sqlite3
from pathlib import Path

db = sqlite3.connect("expenses.db")
DB_PATH = Path(__file__).parent / "expenses.db"


def get_db_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

c = db.cursor()

c.execute("""CREATE TABLE IF NOT EXISTS expenses(
id  INTEGER PRIMARY KEY,
title  TEXT NOT NULL,
amount  REAL NOT NULL,
category  TEXT NOT NULL,
date  TEXT NOT NULL
)""")

# c.execute("INSERT INTO expenses (title, amount, category, date) VALUES (?, ?, ?, ?)",
#          ('appl', 5, 'food', '2026-05-23'))
db.commit()

db.close()