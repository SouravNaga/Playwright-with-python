# conftest.py
import pytest
from playwright.sync_api import sync_playwright
import pandas as pd
import os

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/login")
        page.wait_for_timeout(2000)
        yield page
        browser.close()