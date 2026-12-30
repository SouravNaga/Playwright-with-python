"""
Playwright Mouse Actions সম্পূর্ণ ডেমো
সমস্ত মাউস মেথড একত্রিত করে, প্রতিটি পরীক্ষার ওয়েবসাইটের সাথে মিলিয়ে
চালানোর জন্য: python mouse_actions_demo.py
"""

from playwright.sync_api import sync_playwright


def demo_click(page):
    """সাধারণ ক্লিক, ডাবল ক্লিক, রাইট ক্লিক, মডিফায়ার কী + ক্লিক"""
    print("\n=== 1. Click এর বিভিন্ন রূপ ===")
    page.goto("https://demoqa.com/buttons")

    # ডাবল ক্লিক
    page.locator("#doubleClickBtn").dblclick()
    print("ডাবল ক্লিক:", page.locator("#doubleClickMessage").inner_text())

    # রাইট ক্লিক
    page.locator("#rightClickBtn").click(button="right")
    print("রাইট ক্লিক:", page.locator("#rightClickMessage").inner_text())

    # সাধারণ ক্লিক —— exact=True দিয়ে শুধু "Click Me" ম্যাচ করুন
    page.get_by_role("button", name="Click Me", exact=True).click()
    print("সাধারণ ক্লিক:", page.locator("#dynamicClickMessage").inner_text())

def demo_hover(page):
    """মাউস হোভার - মেনু প্রসারিত করা"""
    print("\n=== 2. Hover ===")
    page.goto("https://demoqa.com/menu")

    # Main Item 2 এ hover → সাবমেনু খুলবে
    page.get_by_text("Main Item 2", exact=True).hover()
    page.wait_for_timeout(500)

    # SUB SUB LIST দৃশ্যমান হওয়ার অপেক্ষা করে hover
    sub_list = page.get_by_text("SUB SUB LIST", exact=True)
    sub_list.wait_for(state="visible", timeout=5000)
    sub_list.hover()
    page.wait_for_timeout(500)

    # Sub Sub Item 1 দৃশ্যমান হওয়ার অপেক্ষা
    sub_item = page.get_by_text("Sub Sub Item 1", exact=True)
    sub_item.wait_for(state="visible", timeout=5000)
    sub_item.hover()

    print("হোভার সফল ✅")

def demo_drag_to(page):
    """উচ্চ-স্তরের API ড্র্যাগ"""
    print("\n=== 3. drag_to() ড্র্যাগ ===")
    page.goto("https://demoqa.com/droppable")

    source = page.locator("#draggable")
    target = page.locator("#droppable")
    source.drag_to(target)
    print("ড্র্যাগ ফলাফল:", page.locator("#droppable p").inner_text())


def demo_mouse_drag_manual(page):
    """নিম্ন-স্তরের API ম্যানুয়াল ড্র্যাগ (mouse.move/down/up)"""
    print("\n=== 4. ম্যানুয়াল ড্র্যাগ (mouse API) ===")
    page.goto("https://demoqa.com/droppable")

    source = page.locator("#draggable")
    target = page.locator("#droppable")

    src_box = source.bounding_box()
    tgt_box = target.bounding_box()

    # মাউস ড্র্যাগের শুরুতে সরান
    page.mouse.move(
        src_box["x"] + src_box["width"] / 2,
        src_box["y"] + src_box["height"] / 2
    )
    # বাম বাটন চাপুন
    page.mouse.down()
    # লক্ষ্য অবস্থানে সরান (steps ইন্টারপোলেটেড ইভেন্টের সংখ্যা নিয়ন্ত্রণ করে)
    page.mouse.move(
        tgt_box["x"] + tgt_box["width"] / 2,
        tgt_box["y"] + tgt_box["height"] / 2,
        steps=10
    )
    # ছেড়ে দিন
    page.mouse.up()
    print("ম্যানুয়াল ড্র্যাগ ফলাফল:", page.locator("#droppable p").inner_text())


def demo_mouse_wheel(page):
    """মাউস হুইল স্ক্রল"""
    print("\n=== 5. mouse.wheel() স্ক্রল ===")
    page.goto("https://demoqa.com/")

    # নিচে স্ক্রল করুন 500 পিক্সেল
    page.mouse.wheel(0, 500)
    page.wait_for_timeout(300)
    print("হুইল স্ক্রল সম্পন্ন হয়েছে")

    # আবার উপরে স্ক্রল করুন
    page.mouse.wheel(0, -500)
    page.wait_for_timeout(300)


def demo_mouse_click_coords(page):
    """নির্দিষ্ট স্থানাঙ্কে ক্লিক"""
    print("\n=== 6. mouse.click(x, y) স্থানাঙ্ক ক্লিক ===")
    page.goto("https://demoqa.com/buttons")

    # পেজের একটি নির্দিষ্ট অবস্থানে ক্লিক করুন (উদাহরণস্বরূপ (100, 100))
    page.mouse.click(100, 100)
    print("স্থানাঙ্ক (100, 100) এ ক্লিক সম্পন্ন হয়েছে")


def demo_force_click(page):
    """জোরপূর্বক ক্লিক - অ্যাকশনেবিলিটি চেক এড়িয়ে যান"""
    print("\n=== 7. force=True জোরপূর্বক ক্লিক ===")
    page.goto("https://demoqa.com/buttons")

    # সাধারণত force ব্যবহার করা হয় যখন এলিমেন্ট অন্যান্য এলিমেন্ট দ্বারা আবৃত থাকে
    # এখানে শুধু syntax প্রদর্শন করা হয়েছে
    page.locator("#doubleClickBtn").click(force=True)
    print("force ক্লিক সম্পন্ন হয়েছে")


def demo_dispatch_event(page):
    """প্রোগ্রামেটিক ক্লিক - সরাসরি ইভেন্ট প্রেরণ"""
    print("\n=== 8. dispatch_event প্রোগ্রামেটিক ক্লিক ===")
    page.goto("https://demoqa.com/buttons")

    page.locator("#doubleClickBtn").dispatch_event("click")
    print("dispatch_event প্রেরণ সম্পন্ন হয়েছে")


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=300)
        page = browser.new_page()

        demo_click(page)
        # demo_hover(page)
        demo_drag_to(page)
        # demo_mouse_drag_manual(page)
        # demo_mouse_wheel(page)
        # demo_mouse_click_coords(page)
        # demo_force_click(page)
        # demo_dispatch_event(page)

        browser.close()
        print("\nসমস্ত মাউস অপারেশন ডেমো সম্পন্ন হয়েছে ✅")


if __name__ == "__main__":
    main()