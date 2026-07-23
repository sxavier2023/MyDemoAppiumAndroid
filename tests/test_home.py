from pages.home_page import HomePage


def test_home_page(driver):

    home = HomePage(driver)

    assert home.get_product_count() == 6


    