import pytest

def sum(a,b):
    return a+b

import pandas as pd
import os

EXCEL_FILE = os.path.join("..", "testdata\\login_data.xlsx")


def load_excel_data(file_path):
    df = pd.read_excel(file_path)
    df = df[["username", "password"]]
    data = df.values.tolist()
    return [tuple(row) for row in data]

@pytest.mark.parametrize("username,password",load_excel_data(EXCEL_FILE))
@pytest.mark.sourav
@pytest.mark.critical
# @pytest.mark.usefixtures("setup","dbconnection")
def test_sample1(setup,dbconnection,username,password):
    # print("Launch browser")
    print(username)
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