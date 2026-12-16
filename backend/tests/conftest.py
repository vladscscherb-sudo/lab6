import sys
import subprocess

try:
    import psycopg2
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "psycopg2-binary"])

import pytest

@pytest.fixture(scope="session", autouse=True)
def init_database():
    from user_backend.db.initdb import initdb
    initdb()