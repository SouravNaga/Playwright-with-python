import pytest
from playwright.async_api import async_playwright,Page,expect

@pytest.mark.asyncio
async def test_loginbyfacebook():
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto("https://www.facebook.com")
        await page.click("input[type='text']")
        await browser.close()
