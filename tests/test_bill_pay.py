from pages.bill_pay_page import BillPayPage

def test_bill_payment_completes_and_appears_in_history(logged_in_page):
    bill_pay = BillPayPage(logged_in_page)
    bill_pay.open()
    bill_pay.pay(
        name="Test Payee",
        address="123 Test Street",
        city="London",
        state="CA",
        zip_code="12345",
        phone="1234567890",
        account="12345",
        amount=50,
        from_account="12345"
    )
    logged_in_page.wait_for_load_state("networkidle")

    bill_pay.confirmation.wait_for(state="visible", timeout=8000)
    assert bill_pay.confirmation.is_visible()
    print(f"Confirmed: {bill_pay.confirmation.inner_text()}")

    logged_in_page.get_by_role("link", name="Accounts Overview").click()
    logged_in_page.wait_for_load_state("networkidle")

    logged_in_page.get_by_role("link", name="12345").click()
    logged_in_page.wait_for_load_state("networkidle")

    transactions = logged_in_page.locator("table#transactionTable tbody tr")
    transactions.first.wait_for(state="visible", timeout=8000)
    assert transactions.count() > 0, "No transactions found in history"

    page_text = logged_in_page.inner_text("table#transactionTable")
    assert "50.00" in page_text, "Payment amount not found in transaction history"
    assert "Test Payee" in page_text, "Payee name not found in transaction history"
    print(f"Payment to Test Payee of $50.00 confirmed in transaction history")
