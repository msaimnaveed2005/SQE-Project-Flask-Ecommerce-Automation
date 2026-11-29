from tests.pages.search_page import SearchPage


def test_search_returns_only_matching_products(browser, live_server, seeded_products):
    search_page = SearchPage(browser, live_server)
    search_page.open()
    search_page.search("PhOnE")

    names = search_page.get_product_names()
    assert names == [seeded_products["phone"]["product_name"]]
