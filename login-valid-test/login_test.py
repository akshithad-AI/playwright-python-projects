from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/login")
    page.wait_for_selector("#username", timeout=15000)
    page.fill("#username","tomsmith")
    page.wait_for_timeout(7000)
    page.fill("#password", "SuperSecretPassword!")
    page.wait_for_timeout(5000)
    page.click("button[type='submit']")

    page.wait_for_timeout(50000)
