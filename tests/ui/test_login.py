from tests.pages.account_menu import AccountMenu
from tests.pages.login_page import LoginPage


def test_valid_login_shows_logout_in_account_menu(browser, live_server, seeded_customer):
    login_page = LoginPage(browser, live_server)
    login_page.open()
    login_page.login(seeded_customer["email"], seeded_customer["password"])

    assert browser.current_url == f"{live_server}/"

    account_menu = AccountMenu(browser)
    account_menu.open()

    assert account_menu.get_logout_text() == "Log Out"


def test_invalid_login_shows_error_and_stays_on_login(browser, live_server, seeded_customer):
    login_page = LoginPage(browser, live_server)
    login_page.open()
    login_page.login(seeded_customer["email"], "incorrect-test-password")

    assert login_page.get_alert_text() == "Incorrect Email or Password"
    assert browser.current_url == f"{live_server}/login"


def test_login_requires_password(browser, live_server, seeded_customer):
    login_page = LoginPage(browser, live_server)
    login_page.open()
    login_page.enter_email(seeded_customer["email"])
    login_page.click_submit()

    assert browser.current_url == f"{live_server}/login"
    assert browser.switch_to.active_element.get_property("name") == "password"
    assert login_page.get_password_validation_message()
