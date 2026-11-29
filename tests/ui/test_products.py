from tests.pages.product_page import ProductPage


def test_home_page_shows_seeded_flash_sale_product(browser, live_server, seeded_products):
    product_page = ProductPage(browser, live_server)
    product_page.open("/")

    phone_name = seeded_products["phone"]["product_name"]
    phone_card = product_page.get_card(phone_name)

    assert phone_card.is_displayed()
