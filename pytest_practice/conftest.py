import pytest
@pytest.fixture
def setup():
    print("browser opened")
    yield
    print("browser closed")

@pytest.fixture(scope="session")
def app_config():
    return {
        "base_url": "https://www.google.com",
        "timeout": 30000,
    }


@pytest.fixture
def sample_user():
    print("sample user")
    return {"name": "Rahul", "role": "tester"}