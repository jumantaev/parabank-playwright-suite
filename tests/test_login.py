import pytest
from pages.login_page import LoginPage
from pages.accounts_page import AccountsPage
from tests.data import INVALID_CREDENTIALS


def test_successful_login(page):
    login = LoginPage(page)
    login.open()
    login.login()
    page.wait_for_load_state("networkidle")

    assert page.url != LoginPage.URL
    assert page.get_by_role("heading", name="Accounts Overview").is_visible(timeout=5000)


def test_invalid_credentials_show_error(page):
    login = LoginPage(page)
    login.open()
    login.login(
        username=INVALID_CREDENTIALS["username"],
        password=INVALID_CREDENTIALS["password"],
    )
    page.wait_for_load_state("networkidle")

    assert login.error_message.is_visible(timeout=5000)
    assert "The username and password could not be verified" in login.error_message.inner_text()


def test_accounts_overview_shows_balance(logged_in_page):
    accounts = AccountsPage(logged_in_page)
    rows = accounts.get_account_rows()

    assert rows.count() > 0, "No accounts found in the table"
    assert rows.first.locator("a").is_visible(), "Account link not visible"
