from playwright.sync_api import Page, Locator
import config


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def _navigate(self, url: str) -> None:
        self.page.goto(url)
        self.page.wait_for_load_state("networkidle")

    def _wait_visible(self, locator: Locator, timeout: int = config.TIMEOUT) -> None:
        locator.wait_for(state="visible", timeout=timeout)
