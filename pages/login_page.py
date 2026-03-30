from playwright.sync_api import Page, Locator
from pages.base_page import BasePage
import config


class LoginPage(BasePage):
    URL = config.BASE_URL + "/index.htm"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username_input: Locator = page.locator('input[name="username"]')
        self.password_input: Locator = page.locator('input[name="password"]')
        self.login_button: Locator = page.locator('input[value="Log In"]')
        self.error_message: Locator = page.locator("p.error")

    def open(self) -> None:
        self._navigate(self.URL)

    def login(self, username: str | None = None, password: str | None = None) -> None:
        self.username_input.fill(username or config.USERNAME)
        self.password_input.fill(password or config.PASSWORD)
        self.login_button.click()
