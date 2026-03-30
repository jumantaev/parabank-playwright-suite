import config

class BillPayPage:
    def __init__(self, page):
        self.page = page
        self.payee_name = page.locator("input[name='payee.name']")
        self.address = page.locator("input[name='payee.address.street']")
        self.city = page.locator("input[name='payee.address.city']")
        self.state = page.locator("input[name='payee.address.state']")
        self.zip_code = page.locator("input[name='payee.address.zipCode']")
        self.phone = page.locator("input[name='payee.phoneNumber']")
        self.account = page.locator("input[name='payee.accountNumber']")
        self.verify_account = page.locator("input[name='verifyAccount']")
        self.amount = page.locator("input[name='amount']")
        self.from_account = page.locator("select[name='fromAccountId']")
        self.send_button = page.get_by_role("button", name="Send Payment")
        self.confirmation = page.get_by_role("heading", name="Bill Payment Complete")

    def open(self):
        self.page.get_by_role("link", name="Bill Pay").click()
        self.page.wait_for_load_state("networkidle")
        self.payee_name.wait_for(state="visible", timeout=8000)

    def pay(self, name, address, city, state, zip_code, phone, account, amount, from_account="12345"):
        self.payee_name.fill(name)
        self.address.fill(address)
        self.city.fill(city)
        self.state.fill(state)
        self.zip_code.fill(zip_code)
        self.phone.fill(phone)
        self.account.fill(account)
        self.verify_account.fill(account)
        self.amount.fill(str(amount))
        self.from_account.select_option(value=from_account)
        self.send_button.click()