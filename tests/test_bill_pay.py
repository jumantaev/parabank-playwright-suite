from pages.bill_pay_page import BillPayPage
from pages.accounts_page import AccountsPage
from tests.data import PAYEE, BILL_PAY_AMOUNT


def test_bill_payment_completes_and_appears_in_history(logged_in_page):
    bill_pay = BillPayPage(logged_in_page)
    bill_pay.open()
    bill_pay.pay(
        name=PAYEE["name"],
        address=PAYEE["address"],
        city=PAYEE["city"],
        state=PAYEE["state"],
        zip_code=PAYEE["zip_code"],
        phone=PAYEE["phone"],
        account=PAYEE["account"],
        amount=BILL_PAY_AMOUNT,
        from_account=PAYEE["account"],
    )
    logged_in_page.wait_for_load_state("networkidle")

    bill_pay.confirmation.wait_for(state="visible")
    assert bill_pay.confirmation.is_visible()

    accounts = AccountsPage(logged_in_page)
    logged_in_page.get_by_role("link", name="Accounts Overview").click()
    logged_in_page.wait_for_load_state("networkidle")
    accounts.click_account(PAYEE["account"])

    transactions = accounts.get_transaction_rows()
    assert transactions.count() > 0, "No transactions found in history"

    table_text = logged_in_page.inner_text("table#transactionTable")
    assert str(BILL_PAY_AMOUNT) + ".00" in table_text, "Payment amount not found in transaction history"
    assert PAYEE["name"] in table_text, "Payee name not found in transaction history"
