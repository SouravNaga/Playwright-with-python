import pytest
@pytest.fixture(scope="module")
def dbconnection():
    print("DB setup started")
    yield
    print("DB setup refused")

@pytest.fixture(scope="function")
def setup():
    print("Launch browser")
    yield
    print("Closing browser")