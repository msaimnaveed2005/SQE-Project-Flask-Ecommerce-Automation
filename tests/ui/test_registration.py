from tests.pages.register_page import RegisterPage


def test_valid_registration_redirects_to_login_with_confirmation(browser, live_server):
    register_page = RegisterPage(browser, live_server)
    register_page.open()
    password = "new-shopper-password"
    register_page.register(
        email="newshopper@example.test",
        username="New Shopper",
        password=password,
        confirm_password=password,
    )

    assert register_page.get_alert_text() == "Account Created Successfully, You can now Login"
    assert browser.current_url == f"{live_server}/login"
