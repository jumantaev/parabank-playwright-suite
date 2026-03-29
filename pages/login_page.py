import config

class LoginPage:
    URL = config.BASE_URL + "/index.htm"

    def __init__(self, page):
        self.page = page
        self.username_input = page.locator('input[name="username"]')
        self.password_input = page.locator('input[name="password"]')
        self.login_button = page.locator('input[value="Log In"]')

    def open(self):
        self.page.goto(self.URL)

    def login(self, username=None, password=None):
        self.username_input.fill(username or config.USERNAME)
        self.password_input.fill(password or config.PASSWORD)
        self.login_button.click()