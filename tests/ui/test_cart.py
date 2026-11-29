from decimal import Decimal

import pytest

from tests.pages.cart_page import CartPage
from tests.pages.login_page import LoginPage
from tests.pages.product_page import ProductPage
from tests.pages.search_page import SearchPage


@pytest.fixture
def cart_with_phone(browser, live_server, seeded_customer, seeded_products):
    login_page = LoginPage(browser, live_server).open()
    login_page.login(seeded_customer["email"], seeded_customer["password"])

    product_name = seeded_products["phone"]["product_name"]
    SearchPage(browser, live_server).search(product_name)
    product_page = ProductPage(browser, live_server)
    product_page.click_add_to_cart(product_name)

    return CartPage(browser, live_server).open(), product_name


def test_add_to_cart_shows_product_with_quantity_one(cart_with_phone):
    cart_page, product_name = cart_with_phone
    assert cart_page.get_quantity(product_name) == "1"


def test_removing_last_product_shows_empty_cart(cart_with_phone):
    cart_page, product_name = cart_with_phone
    cart_page.click_remove(product_name)
    cart_page.open()

    assert cart_page.get_empty_cart_text() == "Your Cart is Empty"


def test_quantity_changes_recalculate_cart_totals(cart_with_phone, seeded_products):
    cart_page, product_name = cart_with_phone
    unit_price = Decimal(str(seeded_products["phone"]["current_price"]))
    delivery_fee = Decimal("200")

    cart_page.click_plus(product_name)

    assert cart_page.get_quantity(product_name) == "2"
    assert Decimal(cart_page.get_subtotal()) == unit_price * 2
    assert Decimal(cart_page.get_total()) == unit_price * 2 + delivery_fee

    cart_page.click_minus(product_name)

    assert cart_page.get_quantity(product_name) == "1"
    assert Decimal(cart_page.get_subtotal()) == unit_price
    assert Decimal(cart_page.get_total()) == unit_price + delivery_fee


def test_navigation_cart_shows_one_after_adding_product(
    browser, live_server, seeded_customer, seeded_products
):
    login_page = LoginPage(browser, live_server).open()
    login_page.login(seeded_customer["email"], seeded_customer["password"])
    cart_page = CartPage(browser, live_server).open()

    assert "fa-cart-shopping" in cart_page.get_navigation_cart_icon_classes()

    product_name = seeded_products["phone"]["product_name"]
    SearchPage(browser, live_server).open().search(product_name)
    ProductPage(browser, live_server).click_add_to_cart(product_name)
    cart_page.open()

    assert "bi-1-square-fill" in cart_page.get_navigation_cart_icon_classes()
