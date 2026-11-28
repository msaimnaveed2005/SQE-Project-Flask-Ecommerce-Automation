from tests.pages.account_menu import AccountMenu
from tests.pages.login_page import LoginPage


def test_valid_login_shows_logout_in_account_menu(browser, live_server, seeded_customer):
    login_page = LoginPage(browser, live_server)
    login_page.open()
    login_page.login(seeded_customer["email"], seeded_customer["password"])

    account_menu = AccountMenu(browser)
    account_menu.open()

    assert browser.current_url == f"{live_server}/"
    assert account_menu.get_logout_text() == "Log Out"
