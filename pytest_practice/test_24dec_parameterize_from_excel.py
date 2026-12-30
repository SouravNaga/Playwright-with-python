# tests/test_excel_parametrize.py
import pytest
import pandas as pd
import os

EXCEL_FILE = os.path.join("..", "testdata\\login_data.xlsx")


def load_excel_data(file_path):
    df = pd.read_excel(file_path)     # DataFrame
    data = df.values.tolist()          # list of lists
    return [tuple(row) for row in data]  # list of tuples


@pytest.mark.parametrize("username,password,expected", load_excel_data(EXCEL_FILE))
def test_login(username, password, expected):
    actual = (username == "admin" and password == "admin123")
    assert actual == expected
    print("username", username, "password", password)