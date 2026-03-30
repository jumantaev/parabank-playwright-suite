from pages.transfer_page import TransferPage

def test_fund_transfer_completes_successfully(logged_in_page):
    transfer = TransferPage(logged_in_page)
    transfer.open()
    transfer.transfer(amount=100)
    logged_in_page.wait_for_load_state("networkidle")

    transfer.confirmation_title.wait_for(state="visible", timeout=8000)
    assert transfer.confirmation_title.is_visible()
    assert transfer.confirmation_message.is_visible()
    print(f"Confirmed: {transfer.confirmation_message.inner_text()}")

def test_transfer_fails_with_empty_amount(logged_in_page):
    transfer = TransferPage(logged_in_page)
    transfer.open()

    logged_in_page.locator("input[value='Transfer']").click()
    logged_in_page.wait_for_timeout(2000)

    error = logged_in_page.locator("p", has_text="The amount cannot be empty")
    assert error.count() == 1
    assert "The amount cannot be empty" in error.inner_text()
    print(f"Validation error found: {error.inner_text()}")