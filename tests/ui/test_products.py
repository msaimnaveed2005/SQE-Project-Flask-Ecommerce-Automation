from tests.pages.product_page import ProductPage
from tests.pages.search_page import SearchPage


def test_home_page_shows_seeded_flash_sale_product(browser, live_server, seeded_products):
    product_page = ProductPage(browser, live_server)
    product_page.open("/")

    phone_name = seeded_products["phone"]["product_name"]
    phone_card = product_page.get_card(phone_name)

    assert phone_card.is_displayed()


def test_product_cards_show_expected_price_and_stock(browser, live_server, seeded_products):
    search_page = SearchPage(browser, live_server)
    search_page.open()
    search_page.search("SQE Test")

    product_page = ProductPage(browser, live_server)

    phone = seeded_products["phone"]
    watch = seeded_products["watch"]

    phone_name = phone["product_name"]
    watch_name = watch["product_name"]

    assert product_page.get_price(phone_name) == f"Ksh {phone['current_price']}"
    assert product_page.get_price(watch_name) == f"Ksh {watch['current_price']}"

    assert product_page.get_stock(phone_name) == f"{phone['in_stock']} Items Left"
    assert product_page.get_stock(watch_name) == f"{watch['in_stock']} Items Left"
