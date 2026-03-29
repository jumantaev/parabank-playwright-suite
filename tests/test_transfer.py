from pages.login_page import LoginPage
from pages.transfer_page import TransferPage

def test_fund_transfer_completes_successfully(page):
    login = LoginPage(page)
    login.open()
    login.login("john", "demo")
    page.wait_for_load_state("networkidle")

    transfer = TransferPage(page)
    transfer.open()
    transfer.transfer(amount=100)
    page.wait_for_load_state("networkidle")

    transfer.confirmation_title.wait_for(state="visible", timeout=8000)
    assert transfer.confirmation_title.is_visible()
    assert transfer.confirmation_message.is_visible()
    print(f"Confirmed: {transfer.confirmation_message.inner_text()}")

def test_transfer_fails_with_empty_amount(page):
    login = LoginPage(page)
    login.open()
    login.login("john", "demo")
    page.wait_for_load_state("networkidle")

    transfer = TransferPage(page)
    transfer.open()

    page.locator("input[value='Transfer']").click()
    page.wait_for_timeout(2000)

    error = page.locator("p", has_text="The amount cannot be empty")
    assert error.count() == 1
    assert "The amount cannot be empty" in error.inner_text()
    print(f"Validation error found: {error.inner_text()}")