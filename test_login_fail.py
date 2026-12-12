from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=800)
    page = browser.new_page()
    page.goto("https://the-internet.herokuapp.com/login")

    page.fill("#username", "tomsmith")
    page.fill("#password", "WrongPassword!")
    page.click("button[type='submit']")

    message = page.inner_text("#flash")
    print(message)

    assert "Your password is invalid!" in message
    print("Negative test passed!")

    browser.close()