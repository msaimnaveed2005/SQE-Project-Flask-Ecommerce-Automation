from tests.pages.cart_page import CartPage
from tests.pages.login_page import LoginPage
from tests.pages.product_page import ProductPage
from tests.pages.search_page import SearchPage


def test_add_to_cart_shows_product_with_quantity_one(
    browser, live_server, seeded_customer, seeded_products
):
    login_page = LoginPage(browser, live_server).open()
    login_page.login(seeded_customer["email"], seeded_customer["password"])

    product_name = seeded_products["phone"]["product_name"]
    SearchPage(browser, live_server).search(product_name)
    product_page = ProductPage(browser, live_server)
    product_page.click_add_to_cart(product_name)

    cart_page = CartPage(browser, live_server).open()
    assert cart_page.get_quantity(product_name) == "1"
