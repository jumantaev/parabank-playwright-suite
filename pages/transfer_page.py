from playwright.sync_api import Page, Locator
from pages.base_page import BasePage


class TransferPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.amount_input: Locator = page.locator("input#amount")
        self.from_account: Locator = page.locator("select#fromAccountId")
        self.to_account: Locator = page.locator("select#toAccountId")
        self.transfer_button: Locator = page.locator("input[value='Transfer']")
        self.confirmation_title: Locator = page.get_by_role("heading", name="Transfer Complete!")
        self.confirmation_message: Locator = page.locator("p", has_text="has been transferred")
        self.empty_amount_error: Locator = page.locator("p", has_text="The amount cannot be empty")

    def open(self) -> None:
        self.page.click("text=Transfer Funds")
        self.page.wait_for_load_state("networkidle")
        self._wait_visible(self.from_account)

    def transfer(self, amount: int | float, from_index: int = 0, to_index: int = 0) -> None:
        self.amount_input.fill(str(amount))
        self.from_account.select_option(index=from_index)
        self.to_account.select_option(index=to_index)
        self.transfer_button.click()
