# tests/test_first.py
import pytest

@pytest.fixture(scope="function")
def setup():
    print("Launch browser")
    yield
    print("Close browser")

@pytest.fixture(scope="module")
def dbconnection():
    print("DB connected successfully")
    yield
    print("DB closed successfully")

@pytest.mark.smoke
def test_addition(setup,dbconnection):
    # print("Launch browser")
    a = 2
    b = 3
    result = a + b
    assert result == 5
    print("Success: test_addition")
    # print("Close browser")

@pytest.mark.smoke
def test_string_uppercase(setup,dbconnection):
    # print("Launch browser")
    text = "playwright"
    assert text.upper() == "PLAYWRIGHT"
    print("Success: test_string_uppercase")
    # print("Close browser")

@pytest.mark.regression
@pytest.mark.usefixtures("setup","dbconnection","sample_user")
def test_list_contains():
    # print("Launch browser")
    fruits = ["apple", "banana", "mango"]
    assert "banana" in fruits
    print("Success: test_list_contains")
    # print("Close browser")

