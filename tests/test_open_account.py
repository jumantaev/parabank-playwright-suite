from pages.open_account_page import OpenAccountPage
from pages.transfer_page import TransferPage
from tests.data import TRANSFER_AMOUNT


def test_open_new_account_and_transfer(logged_in_page):
    open_account = OpenAccountPage(logged_in_page)
    open_account.open()
    new_account_number = open_account.create_account(OpenAccountPage.SAVINGS)

    assert new_account_number.isdigit(), "Account number should be numeric"

    transfer = TransferPage(logged_in_page)
    logged_in_page.get_by_role("link", name="Transfer Funds").click()
    logged_in_page.wait_for_load_state("networkidle")
    logged_in_page.wait_for_function(
        "document.querySelector('select#toAccountId').options.length > 1"
    )

    logged_in_page.locator("#toAccountId").select_option(new_account_number)
    logged_in_page.locator("#amount").fill(str(TRANSFER_AMOUNT))
    logged_in_page.get_by_role("button", name="Transfer").click()
    logged_in_page.wait_for_load_state("networkidle")

    transfer.confirmation_title.wait_for(state="visible")
    assert transfer.confirmation_title.is_visible()
