def test_open_new_account_and_transfer(logged_in_page):
    logged_in_page.get_by_role("link", name="Open New Account").click()
    logged_in_page.wait_for_load_state("networkidle")
    logged_in_page.locator("#type").select_option("1")
    logged_in_page.get_by_role("button", name="Open New Account").click()
    logged_in_page.wait_for_load_state("networkidle")

    new_account = logged_in_page.locator("#newAccountId")
    new_account.wait_for(state="visible", timeout=8000)
    new_account_number = new_account.inner_text()
    print(f"New account created: {new_account_number}")

    assert new_account_number.isdigit(), "Account number should be numeric"

    logged_in_page.get_by_role("link", name="Transfer Funds").click()
    logged_in_page.wait_for_load_state("networkidle")
    logged_in_page.wait_for_function(
        "document.querySelector('select#toAccountId').options.length > 1"
    )

    logged_in_page.locator("#toAccountId").select_option(new_account_number)
    logged_in_page.locator("#amount").fill("100")
    logged_in_page.get_by_role("button", name="Transfer").click()
    logged_in_page.wait_for_load_state("networkidle")

    confirmation = logged_in_page.get_by_role("heading", name="Transfer Complete!")
    confirmation.wait_for(state="visible", timeout=8000)
    assert confirmation.is_visible()
    print(f"Transfer to account {new_account_number} completed")