from pages.transfer_page import TransferPage
from tests.data import TRANSFER_AMOUNT


def test_fund_transfer_completes_successfully(logged_in_page):
    transfer = TransferPage(logged_in_page)
    transfer.open()
    transfer.transfer(amount=TRANSFER_AMOUNT)
    logged_in_page.wait_for_load_state("networkidle")

    transfer.confirmation_title.wait_for(state="visible")
    assert transfer.confirmation_title.is_visible()
    assert transfer.confirmation_message.is_visible()


def test_transfer_fails_with_empty_amount(logged_in_page):
    transfer = TransferPage(logged_in_page)
    transfer.open()
    transfer.transfer_button.click()
    logged_in_page.wait_for_timeout(2000)

    assert transfer.empty_amount_error.count() == 1
    assert "The amount cannot be empty" in transfer.empty_amount_error.inner_text()
