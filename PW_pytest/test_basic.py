from playwright.sync_api import Page, expect


def test_basic(page: Page):
    page.goto("https://www.facebook.com")
    expect(page).to_have_url(
        "https://www.facebook.com/")

def test_basic2(page: Page):
    page.goto("https://www.facebook.com")
    page.title()
    expect(page).to_have_title("Facebook")