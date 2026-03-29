from pages.login_page import LoginPage

def test_successful_login(page):
    login = LoginPage(page)
    login.open()
    login.login("john", "demo")
    page.wait_for_load_state("networkidle")
    assert page.url != LoginPage.URL
    assert page.get_by_role("heading", name="Accounts Overview").is_visible(timeout=5000)