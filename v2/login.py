from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    context = browser.new_context()

    page = context.new_page()

    # open login page
    page.goto("https://www.linkedin.com/login")

    print("Login manually. You have 2 minutes.")

    page.wait_for_timeout(120000)

    # save login session
    context.storage_state(path="auth.json")

    print("Login session saved!")

    browser.close()