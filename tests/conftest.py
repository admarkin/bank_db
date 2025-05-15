import pytest
import psycopg2
from loader import DB_CONFIG, run_ddl_scripts
import os

REQUESTS_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), '..', 'scripts', 'requests')
)

def load_sql(name: str) -> str:
    path = os.path.join(REQUESTS_DIR, name)
    with open(path, encoding='utf-8') as f:
        return f.read()

@pytest.fixture(scope="session")
def db_connection():
    conn = psycopg2.connect(**DB_CONFIG)
    conn.autocommit = False
    run_ddl_scripts(conn)
    yield conn
    conn.close()

@pytest.fixture(autouse=True)
def db(db_connection):
    cur = db_connection.cursor()
    yield cur
    db_connection.rollback()
    cur.close()