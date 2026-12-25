import pytest

def sum(a,b):
    return a+b
def setup_function(function):
    print("Launch browser")
def teardown_function(function):
    print("Close browser")
def setup_module(function):
    print("DB connection setup started")
def teardown_module(function):
    print("DB connection refused")
def test_sample1():
    # print("Launch browser")
    print("Login action")
    # print("Close browser")
def test_sample2():
    # print("Launch browser")
    print(sum(1,2))
    print("Add to cart")
    # print("Close browser")
def test_sample3():
    # print("Launch browser")
    print("Logout action")
    # print("Close browser")
def test_sample4():
    # print("Launch browser")
    print("Favorite action")
    # print("Close browser")