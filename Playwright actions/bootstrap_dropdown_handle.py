from playwright.sync_api import sync_playwright, expect
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()
    page.goto("https://getbootstrap.com/docs/5.3/components/dropdowns/")
    page.locator("//button[contains(text(),'Dropdown button')]").first.click()
    page.locator("//a[@class='dropdown-item' and contains(text(),'Another action')]").first.click()
    page.wait_for_timeout(2000)
    browser.close()