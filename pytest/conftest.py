import pytest
@pytest.fixture
def setup():
    print("browser opened")
    yield
    print("browser closed")