from playwright.sync_api import Page, Locator
from pages.base_page import BasePage


class OpenAccountPage(BasePage):
    SAVINGS = "1"
    CHECKING = "0"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.account_type: Locator = page.locator("#type")
        self.open_button: Locator = page.get_by_role("button", name="Open New Account")
        self.new_account_id: Locator = page.locator("#newAccountId")

    def open(self) -> None:
        self.page.get_by_role("link", name="Open New Account").click()
        self.page.wait_for_load_state("networkidle")

    def create_account(self, account_type: str = SAVINGS) -> str:
        self.account_type.select_option(account_type)
        self.open_button.click()
        self.page.wait_for_load_state("networkidle")
        self._wait_visible(self.new_account_id)
        return self.new_account_id.inner_text()
