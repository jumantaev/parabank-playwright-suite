import config
from pages.login_page import LoginPage

def test_open_new_account_and_transfer(page):
    # Login
    login = LoginPage(page)
    login.open()
    login.login()
    page.wait_for_load_state("networkidle")

    # Open new savings account
    page.get_by_role("link", name="Open New Account").click()
    page.wait_for_load_state("networkidle")
    page.locator("#type").select_option("1")
    page.get_by_role("button", name="Open New Account").click()
    page.wait_for_load_state("networkidle")

    # Get the new account number dynamically
    new_account = page.locator("#newAccountId")
    new_account.wait_for(state="visible", timeout=8000)
    new_account_number = new_account.inner_text()
    print(f"New account created: {new_account_number}")

    # Assert account was created
    assert new_account_number.isdigit(), "Account number should be numeric"

    # Navigate to transfer
    page.get_by_role("link", name="Transfer Funds").click()
    page.wait_for_load_state("networkidle")
    page.wait_for_function(
        "document.querySelector('select#toAccountId').options.length > 1"
    )

    # Transfer to new account
    page.locator("#toAccountId").select_option(new_account_number)
    page.locator("#amount").fill("100")
    page.get_by_role("button", name="Transfer").click()
    page.wait_for_load_state("networkidle")

    # Assert transfer completed
    confirmation = page.get_by_role("heading", name="Transfer Complete!")
    confirmation.wait_for(state="visible", timeout=8000)
    assert confirmation.is_visible()
    print(f"Transfer to account {new_account_number} completed")