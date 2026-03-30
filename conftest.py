import pytest
import os
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        headless = os.getenv("CI") == "true"
        browser = p.chromium.launch(headless=headless)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

@pytest.fixture
def logged_in_page(page):
    login = LoginPage(page)
    login.open()
    login.login()
    page.wait_for_load_state("networkidle")
    return page