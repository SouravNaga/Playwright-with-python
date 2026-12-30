from playwright.sync_api import sync_playwright, expect
with sync_playwright() as p:
    browser = p.chromium.launch(headless = False, slow_mo=500)
    page = browser.new_page()
    page.goto("https://demoqa.com/radio-button")
    page.locator('#yesRadio').click()
    message = page.locator("//p[contains(text(),'You have selected ')]").text_content()
    print(message)
    if page.locator('#yesRadio').is_enabled():
        print("Success")
    else:
        print("Fail")

    expect(page.locator('#noRadio'),message="Expected #noRadio to be disabled, but it was enabled").to_be_disabled()
    print("Success: #noRadio is disabled")
    browser.close()