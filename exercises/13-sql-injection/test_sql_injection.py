from conftest import load

impl = load(__file__)

import sqlite3
import pytest

@pytest.fixture
def db():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (id INTEGER, name TEXT)")
    connection.executemany("INSERT INTO users VALUES (?, ?)", [(1, "asha"), (2, "O'Brien")])
    yield connection
    connection.close()

def test_injection_returns_nothing(db):
    assert impl.find_users(db, "x' OR '1'='1") == []

def test_apostrophe_in_name(db):
    assert impl.find_users(db, "O'Brien") == [2]
