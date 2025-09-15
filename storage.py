from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd

DB_PATH = Path("data/expenses.db")


def connect(path: Path = DB_PATH) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.execute("""CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY, spent_on TEXT NOT NULL, description TEXT NOT NULL,
        amount REAL NOT NULL CHECK(amount > 0), category TEXT NOT NULL
    )""")
    return connection


def add_expense(spent_on: str, description: str, amount: float, category: str) -> None:
    with connect() as connection:
        connection.execute(
            "INSERT INTO expenses (spent_on, description, amount, category) VALUES (?, ?, ?, ?)",
            (spent_on, description, amount, category),
        )


def load_expenses() -> pd.DataFrame:
    with connect() as connection:
        return pd.read_sql_query("SELECT * FROM expenses ORDER BY spent_on DESC, id DESC", connection)


def import_expenses(frame: pd.DataFrame) -> int:
    required = {"spent_on", "description", "amount", "category"}
    if not required <= set(frame.columns):
        raise ValueError("CSV must contain spent_on, description, amount, and category columns.")
    clean = frame[list(required)].copy()
    clean["amount"] = pd.to_numeric(clean["amount"], errors="raise")
    if (clean["amount"] <= 0).any():
        raise ValueError("Every amount must be greater than zero.")
    with connect() as connection:
        clean.to_sql("expenses", connection, if_exists="append", index=False)
    return len(clean)

