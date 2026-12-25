import pytest

def sum(a,b):
    return a+b

@pytest.mark.sourav
def test_sample1(setup,dbconnection):
    # print("Launch browser")
    print("Login action")
    # print("Close browser")

@pytest.mark.atri
def test_sample2(setup,dbconnection):
    # print("Launch browser")
    print(sum(1,2))
    print("Add to cart")
    # print("Close browser")
@pytest.mark.atri
def test_sample3(setup,dbconnection):
    # print("Launch browser")
    print("Logout action")
    # print("Close browser")

@pytest.mark.atri
@pytest.mark.sourav
@pytest.mark.usefixtures("setup","dbconnection")
def test_sample4():
    # print("Launch browser")
    print("Favorite action")
    # print("Close browser")