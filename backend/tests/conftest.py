import pytest
from user_backend.db.initdb import initdb

@pytest.fixture(scope="session", autouse=True)
def init_database():
    initdb()