from playwright.sync_api import Page, Locator
from pages.base_page import BasePage
import config


class AccountsPage(BasePage):
    URL = config.BASE_URL + "/overview.htm"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.accounts_table: Locator = page.locator("table#accountTable")
        self.account_rows: Locator = self.accounts_table.locator("tbody tr")

    def open(self) -> None:
        self._navigate(self.URL)

    def get_account_rows(self) -> Locator:
        self._wait_visible(self.accounts_table)
        return self.account_rows

    def click_account(self, account_number: str) -> None:
        self.page.get_by_role("link", name=account_number).click()
        self.page.wait_for_load_state("networkidle")

    def get_transaction_rows(self) -> Locator:
        table = self.page.locator("table#transactionTable tbody tr")
        table.first.wait_for(state="visible", timeout=config.TIMEOUT)
        return table
