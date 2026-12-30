from playwright.sync_api import sync_playwright, expect
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()
    page.goto("https://demoqa.com/select-menu")
    page.locator("#oldSelectMenu").select_option(value="1")
    page.locator("#oldSelectMenu").select_option(label="Blue")
    page.locator("#oldSelectMenu").select_option(index=2)
    page.locator("#cars").select_option(value=["volvo", "saab", "opel"])
    page.wait_for_timeout(2000)
    browser.close()