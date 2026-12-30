import pytest
from playwright.sync_api import expect
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXCEL_FILE = os.path.join(BASE_DIR, "testdata", "login_data.xlsx")

print(EXCEL_FILE)  # যাচাই করে দেখো ফাইলটি আসলেই আছে কি না
def load_excel_data(file_path):
    df = pd.read_excel(file_path)     # DataFrame
    data = df.values.tolist()          # list of lists
    return [tuple(row) for row in data]  # list of tuples

@pytest.mark.parametrize("username,password,expected",load_excel_data(EXCEL_FILE))
def test_textbox(page,username, password, expected):
    print(page.title)
    txt_username = page.locator("//input[@id='username']")
    txt_password = page.locator("//input[@id='password']")
    btn_login = page.locator("//button[@type='submit']")
    msg_error = page.locator("//div[@id='flash']")
    # txt_username.type("atriffsddsffdsfdsfdfdfggfd")
    # txt_username.clear()
    # txt_username.fill("sourav")
    # txt_username.clear()
    txt_username.press_sequentially(username,delay=100)
    txt_password.type(password)
    btn_login.click()
    print(msg_error.inner_text())
    expect(msg_error).to_contain_text("Your username is invalid")



