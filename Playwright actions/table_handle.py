from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()
    page.goto("https://demoqa.com/webtables")

    # একবারে পুরো tbody বের করুন
    table = page.locator("table tbody tr").evaluate_all(
        "rows => rows.map(r => "
        "Array.from(r.querySelectorAll('td'), c => c.innerText.trim()))"
    )

    for row in table:
        print(row)

    browser.close()