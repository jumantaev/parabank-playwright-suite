from pages.login_page import LoginPage

def test_successful_login(page):
    login = LoginPage(page)
    login.open()
    login.login("john", "demo")
    page.wait_for_load_state("networkidle")
    assert page.url != LoginPage.URL
    assert page.get_by_role("heading", name="Accounts Overview").is_visible(timeout=5000)

def test_accounts_overview_shows_balance(page):
    login = LoginPage(page)
    login.open()
    login.login("john", "demo")
    page.wait_for_load_state("networkidle")
    
    accounts_table = page.locator("table#accountTable")
    accounts_table.wait_for(state="visible", timeout=5000)
    
    rows = accounts_table.locator("tbody tr")
    assert rows.count() > 0, "No accounts found in the table"
    
    first_row = rows.first
    account_link = first_row.locator("a")
    assert account_link.is_visible(), "Account link not visible"
    print(f"Found account: {account_link.inner_text()}")