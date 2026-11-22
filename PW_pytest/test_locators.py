from os import name
from time import time

from playwright.sync_api import Page,expect

def test_locator(page: Page):
    page.goto("https://playwrightlab.github.io/locators.html#get-by-role")
    #page.get_by_role
    page.get_by_role('button',name ='Submit order').click()
    page.get_by_role('link',name ='Documentation').click()
    expect(page.get_by_role('heading',name ='Account settings')).to_be_visible()
    page.wait_for_timeout(5000)

'''
    page.get_by_label()
    page.get_by_placeholder('Account settings')
    page.get_by_text('Submit order').click()
    page.get_by_alt_text('Account settings')
    page.get_by_title('Account settings')
    
    Testing website: https://playwrightlab.github.io/locators.html#get-by-role
'''