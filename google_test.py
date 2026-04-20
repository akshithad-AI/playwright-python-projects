from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.google.com/?hl=en")
    page.wait_for_selector("textarea[name='q']", timeout=10000)
    page.click("textarea[name='q']")
    page.wait_for_timeout(1000)
    page.keyboard.type("Playwright Python", delay=100)
    page.keyboard.press("Enter")

    page.wait_for_timeout(50000)

