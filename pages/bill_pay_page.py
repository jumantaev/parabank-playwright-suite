from playwright.sync_api import Page, Locator
from pages.base_page import BasePage


class BillPayPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.payee_name: Locator = page.locator("input[name='payee.name']")
        self.address: Locator = page.locator("input[name='payee.address.street']")
        self.city: Locator = page.locator("input[name='payee.address.city']")
        self.state: Locator = page.locator("input[name='payee.address.state']")
        self.zip_code: Locator = page.locator("input[name='payee.address.zipCode']")
        self.phone: Locator = page.locator("input[name='payee.phoneNumber']")
        self.account: Locator = page.locator("input[name='payee.accountNumber']")
        self.verify_account: Locator = page.locator("input[name='verifyAccount']")
        self.amount: Locator = page.locator("input[name='amount']")
        self.from_account: Locator = page.locator("select[name='fromAccountId']")
        self.send_button: Locator = page.get_by_role("button", name="Send Payment")
        self.confirmation: Locator = page.get_by_role("heading", name="Bill Payment Complete")

    def open(self) -> None:
        self.page.get_by_role("link", name="Bill Pay").click()
        self.page.wait_for_load_state("networkidle")
        self._wait_visible(self.payee_name)

    def pay(
        self,
        name: str,
        address: str,
        city: str,
        state: str,
        zip_code: str,
        phone: str,
        account: str,
        amount: int | float,
        from_account: str = "12345",
    ) -> None:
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
