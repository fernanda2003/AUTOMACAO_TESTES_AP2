import os
import sqlite3
import pytest
import database


TEST_DB = "test.db"


@pytest.fixture(scope="function")
def db_connection():
    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)

    os.environ["DATABASE_URL"] = TEST_DB
    database.DATABASE_URL = TEST_DB

    conn = sqlite3.connect(TEST_DB)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            estoque INTEGER NOT NULL,
            preco REAL NOT NULL
        )
    """)

    cursor.execute("""
        INSERT INTO produtos (id, nome, estoque, preco)
        VALUES
        (1, 'Mouse', 10, 150.0),
        (2, 'teclado', 0, 50.0)
    """)

    conn.commit()

    yield conn

    conn.close()

    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)