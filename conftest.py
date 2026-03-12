import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        page = browser.new_page()
        page.goto("https://www.demoblaze.com/cart.html")
        yield page
        browser.close()
        browser.close()