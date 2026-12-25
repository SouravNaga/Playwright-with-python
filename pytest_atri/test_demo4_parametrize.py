import pytest

def sum(a,b):
    return a+b

@pytest.mark.parametrize("user,password",[
    ("admin",""),
    ("sourav","sad"),
    ("admin","admin"),
    ("","atri")
])
@pytest.mark.sourav
@pytest.mark.critical
# @pytest.mark.usefixtures("setup","dbconnection")
def test_sample1(setup,dbconnection,user,password):
    # print("Launch browser")
    print(user)
    print(password)
    print("Login action success")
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