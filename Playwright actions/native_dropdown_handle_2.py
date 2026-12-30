from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()
    page.goto("https://demoqa.com/select-menu")

    # ========== প্রথম ড্রপডাউন: Select Value ==========
    # ধাপ ১: ট্রিগার এলিমেন্টে ক্লিক করুন (React Select-এর কন্ট্রোল কন্টেইনার)
    page.locator("#withOptGroup").click()

    # ধাপ ২: অপশন মেনু লোড হওয়ার জন্য অপেক্ষা করুন
    # React Select-এর অপশন সাধারণত role="option" সহ div
    page.locator("#withOptGroup [role='option']").first.wait_for()

    # ধাপ ৩: লক্ষ্য অপশনে ক্লিক করুন (টেক্সট অনুযায়ী)
    page.locator("#withOptGroup [role='option']", has_text="Group 1, option 1").click()

    # ========== দ্বিতীয় ড্রপডাউন: Select One ==========
    # ধাপ ১: ট্রিগার এলিমেন্টে ক্লিক করুন
    page.locator("#selectOne").click()

    # ধাপ ২: অপশন মেনু লোড হওয়ার জন্য অপেক্ষা করুন
    page.locator("#selectOne [role='option']").first.wait_for()

    # ধাপ ৩: লক্ষ্য অপশনে ক্লিক করুন
    page.locator("#selectOne [role='option']", has_text="Mr.").click()

    browser.close()