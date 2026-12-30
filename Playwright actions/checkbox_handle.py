from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()
    page.goto("https://demoqa.com/checkbox")
    home_switcher = page.locator(
        "//span[@title = 'Home']/preceding-sibling::span[contains(@class,'rc-tree-switcher')]"
    )
    documents_switcher = page.locator(
        "//span[@title = 'Documents']/preceding-sibling::span[contains(@class,'rc-tree-switcher')]"
    )
    office_switcher = page.locator(
        "//span[@title = 'Office']/preceding-sibling::span[contains(@class,'rc-tree-switcher')]"
    )
    general_checkbox = page.locator(
        "//span[@title = 'General']/preceding-sibling::span[@role='checkbox']"
    )
    downloads_switcher = page.locator(
        "//span[@title = 'Downloads']/preceding-sibling::span[contains(@class,'rc-tree-switcher')]"
    )
    excel_checkbox = page.locator(
        "//span[@title = 'Excel File.doc']/preceding-sibling::span[@role='checkbox']"
    )

    home_switcher.click()
    documents_switcher.click()
    office_switcher.click()
    general_checkbox.check()
    expect(general_checkbox, message="Not checked").to_be_checked(checked=True)
    print("general_checkbox is checked ")
    downloads_switcher.click()
    excel_checkbox.check()

    browser.close()