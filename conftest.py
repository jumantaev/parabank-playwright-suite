import os
import pytest
from pathlib import Path
from playwright.sync_api import sync_playwright, Browser, Page
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def browser() -> Browser:
    with sync_playwright() as p:
        headless = os.getenv("CI") == "true"
        b = p.chromium.launch(headless=headless)
        yield b
        b.close()


@pytest.fixture
def page(browser: Browser) -> Page:
    p = browser.new_page()
    yield p
    p.close()


@pytest.fixture
def logged_in_page(page: Page) -> Page:
    login = LoginPage(page)
    login.open()
    login.login()
    page.wait_for_load_state("networkidle")
    return page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page: Page | None = item.funcargs.get("page") or item.funcargs.get("logged_in_page")
        if page:
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)
            page.screenshot(path=f"screenshots/{item.name}.png")
