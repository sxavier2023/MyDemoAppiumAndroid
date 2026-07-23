from pages.home_page import HomePage


def test_scroll_to_last_product(driver):

    home = HomePage(driver)

    home.scroll_to_product("Test.allTheThings() T-Shirt")

    assert home.is_last_product_displayed()