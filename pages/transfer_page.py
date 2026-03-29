import config

class TransferPage:
    def __init__(self, page):
        self.page = page
        self.amount_input = page.locator("input#amount")
        self.from_account = page.locator("select#fromAccountId")
        self.to_account = page.locator("select#toAccountId")
        self.transfer_button = page.locator("input[value='Transfer']")
        self.confirmation_title = page.get_by_role("heading", name="Transfer Complete!")
        self.confirmation_message = page.locator("p", has_text="has been transferred")

    def open(self):
        self.page.click("text=Transfer Funds")
        self.page.wait_for_load_state("networkidle")
        self.from_account.wait_for(state="visible", timeout=8000)

    def transfer(self, amount, from_index=0, to_index=0):
        self.amount_input.fill(str(amount))
        self.from_account.select_option(index=from_index)
        self.to_account.select_option(index=to_index)
        self.transfer_button.click()