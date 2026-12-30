from playwright.sync_api import sync_playwright, expect


def demo_fill(page):
    """fill() - দ্রুত টেক্সট বসানো (সবচেয়ে নির্ভরযোগ্য)"""
    print("\n=== 1. fill() টেক্সট বসানো ===")
    page.goto("https://demoqa.com/text-box")

    page.locator("#userName").fill("Rahim Uddin")
    page.locator("#userEmail").fill("rahim@example.com")
    page.locator("#currentAddress").fill("Dhaka, Bangladesh")
    page.locator("#permanentAddress").fill("Same as above")

    print("userName এর মান:", page.locator("#userName").input_value())
    print("userEmail এর মান:", page.locator("#userEmail").input_value())


def demo_press(page):
    """press() - নির্দিষ্ট কী চাপা"""
    print("\n=== 2. press() নির্দিষ্ট কী ===")
    page.goto("https://demoqa.com/text-box")

    page.locator("#userName").fill("Hello")

    # Enter চাপা
    page.locator("#userName").press("Enter")
    print("Enter চাপা হয়েছে")

    # Ctrl+A দিয়ে সব সিলেক্ট
    page.locator("#userName").press("Control+A")
    print("Ctrl+A চাপা হয়েছে")

    # Backspace দিয়ে মুছে ফেলা
    page.locator("#userName").press("Backspace")
    print("Backspace চাপা হয়েছে, এখন মান:", page.locator("#userName").input_value())

    # Tab দিয়ে পরের ফিল্ডে যাওয়া
    page.locator("#userName").press("Tab")
    print("Tab চাপা হয়েছে")


def demo_type_slow(page):
    """type() - ধীরে ধীরে টাইপ করা (প্রতিটি অক্ষরে ইভেন্ট)"""
    print("\n=== 3. type() ধীরে টাইপ ===")
    page.goto("https://demoqa.com/text-box")

    page.locator("#userName").type("Slow Typing", delay=100)
    print("type() ফলাফল:", page.locator("#userName").input_value())


def demo_press_sequentially(page):
    """press_sequentially() - নতুন সংস্করণে type() এর বিকল্প"""
    print("\n=== 4. press_sequentially() ===")
    page.goto("https://demoqa.com/text-box")

    page.locator("#userName").press_sequentially("Hello World", delay=100)
    print("press_sequentially() ফলাফল:", page.locator("#userName").input_value())
def demo_keyboard_shortcuts(page):
    """সাধারণ কীবোর্ড শর্টকাট: Ctrl+C, Ctrl+V, Ctrl+Z"""
    print("\n=== 8. কীবোর্ড শর্টকাট ===")
    page.goto("https://demoqa.com/text-box")

    # প্রথম ফিল্ডে লেখা
    page.locator("#userName").fill("Copy This Text")

    # সব সিলেক্ট করে কপি
    page.locator("#userName").click()
    page.keyboard.press("Control+A")
    page.keyboard.press("Control+C")
    print("কপি সম্পন্ন")

    # দ্বিতীয় ফিল্ডে পেস্ট
    page.locator("#userEmail").click()
    page.keyboard.press("Control+V")
    print("পেস্ট ফলাফল (userEmail):", page.locator("#userEmail").input_value())

    # Undo
    page.keyboard.press("Control+Z")
    print("Undo করার পর (userEmail):", page.locator("#userEmail").input_value())


def demo_clear_and_fill(page):
    """fill("") দিয়ে মুছে ফেলা"""
    print("\n=== 9. fill('') দিয়ে মুছে ফেলা ===")
    page.goto("https://demoqa.com/text-box")

    page.locator("#userName").fill("Some Text")
    print("আগে:", page.locator("#userName").input_value())

    page.locator("#userName").fill("")
    print("মুছে ফেলার পর:", repr(page.locator("#userName").input_value()))


def demo_submit_form(page):
    """সম্পূর্ণ ফর্ম পূরণ ও সাবমিট"""
    print("\n=== 10. ফর্ম পূরণ ও সাবমিট ===")
    page.goto("https://demoqa.com/text-box")

    page.locator("#userName").fill("Rahim")
    page.locator("#userEmail").fill("rahim@example.com")
    page.locator("#currentAddress").fill("Dhaka")
    page.locator("#permanentAddress").fill("Chattogram")
    page.locator("#submit").click()

    # ফলাফল যাচাই
    output = page.locator("#output").inner_text()
    print("ফর্ম সাবমিট ফলাফল:\n", output)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=300)
    page = browser.new_page()
    demo_fill(page)
    demo_press(page)
    demo_type_slow(page)
    demo_press_sequentially(page)
    demo_keyboard_shortcuts(page)
    demo_clear_and_fill(page)
    demo_submit_form(page)

    browser.close()