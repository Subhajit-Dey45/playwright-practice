from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://example.com")

    title = page.title()
    print("Page title:", title)

    assert title == "Example Domain"
    print("Test passed!")

    browser.close()