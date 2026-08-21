import pytest

@pytest.fixture(scope="session")
def BaseClass():
    print("I'm the BaseClass!")