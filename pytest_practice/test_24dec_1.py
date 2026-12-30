# tests/test_first.py
import pytest

def setup_function(function):
    print("Launch browser")
def teardown_function(function):
    print("Close browser")

def setup_module(function):
    print("DB setup is done")
def teardown_module(function):
    print("DB teardown is done")

def test_addition():
    # print("Launch browser")
    a = 2
    b = 3
    result = a + b
    assert result == 5
    print("Success: test_addition")
    # print("Close browser")


def test_string_uppercase():
    # print("Launch browser")
    text = "playwright"
    assert text.upper() == "PLAYWRIGHT"
    print("Success: test_string_uppercase")
    # print("Close browser")


def test_list_contains():
    # print("Launch browser")
    fruits = ["apple", "banana", "mango"]
    assert "banana" in fruits
    print("Success: test_list_contains")
    # print("Close browser")