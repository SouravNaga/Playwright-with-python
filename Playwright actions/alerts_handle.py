"""
Playwright Alerts / Dialogs ডেমো
চালানোর জন্য: python alerts_demo.py
"""

from playwright.sync_api import sync_playwright


def demo_alert(page):
    """সাধারণ Alert - শুধু OK থাকে"""
    print("\n=== 1. সাধারণ Alert ===")
    page.goto("https://demoqa.com/alerts")

    # handler আগে রেজিস্টার
    def handle(dialog):
        print("Dialog type:", dialog.type)
        print("Dialog message:", dialog.message)
        dialog.accept()   # OK চাপা

    page.on("dialog", handle)

    # তারপর action ট্রিগার
    page.locator("#alertButton").click()

    # ফলাফল যাচাই
    print("Result:", page.locator("#alertButton").inner_text())


def demo_timer_alert(page):
    """Timer Alert - ৫ সেকেন্ড পর আসে"""
    print("\n=== 2. Timer Alert (৫ সেকেন্ড পর) ===")
    page.goto("https://demoqa.com/alerts")

    def handle(dialog):
        print("Timer Alert message:", dialog.message)
        dialog.accept()

    page.on("dialog", handle)

    page.locator("#timerAlertButton").click()
    # Playwright handler-এর অপেক্ষা করে, ৫ সেকেন্ড পর dialog এলে handle হবে
    page.wait_for_timeout(6000)
    print("Timer alert হ্যান্ডেল হয়েছে")


def demo_confirm_accept(page):
    """Confirm - OK চাপা (accept)"""
    print("\n=== 3. Confirm - Accept ===")
    page.goto("https://demoqa.com/alerts")

    def handle(dialog):
        print("Confirm message:", dialog.message)
        dialog.accept()   # OK

    page.on("dialog", handle)

    page.locator("#confirmButton").click()
    print("Confirm result:", page.locator("#confirmResult").inner_text())


def demo_confirm_dismiss(page):
    """Confirm - Cancel চাপা (dismiss)"""
    print("\n=== 4. Confirm - Dismiss ===")
    page.goto("https://demoqa.com/alerts")

    def handle(dialog):
        print("Confirm message:", dialog.message)
        dialog.dismiss()   # Cancel

    page.on("dialog", handle)

    page.locator("#confirmButton").click()
    print("Confirm result:", page.locator("#confirmResult").inner_text())


def demo_prompt_accept(page):
    """Prompt - টেক্সট দিয়ে OK"""
    print("\n=== 5. Prompt - Accept with text ===")
    page.goto("https://demoqa.com/alerts")

    def handle(dialog):
        print("Prompt message:", dialog.message)
        print("Prompt default value:", dialog.default_value)
        dialog.accept("Rahim")   # টেক্সট দিয়ে OK

    page.on("dialog", handle)

    page.locator("#promtButton").click()
    print("Prompt result:", page.locator("#promptResult").inner_text())


def demo_prompt_dismiss(page):
    """Prompt - Cancel"""
    print("\n=== 6. Prompt - Dismiss ===")
    page.goto("https://demoqa.com/alerts")

    def handle(dialog):
        print("Prompt message:", dialog.message)
        dialog.dismiss()   # Cancel

    page.on("dialog", handle)

    page.locator("#promtButton").click()
    print("Prompt dismissed")


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        demo_alert(page)
        demo_timer_alert(page)
        demo_confirm_accept(page)
        demo_confirm_dismiss(page)
        demo_prompt_accept(page)
        demo_prompt_dismiss(page)

        browser.close()
        print("\nসব alert ডেমো সম্পন্ন ✅")


if __name__ == "__main__":
    main()