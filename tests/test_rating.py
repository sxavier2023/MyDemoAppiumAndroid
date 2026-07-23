from pages.home_page import HomePage
from pages.product_page import ProductPage


def test_close_the_rating_popup(driver):
    home = HomePage(driver)
    product = ProductPage(driver)
    home.open_product(1)
    product.is_one_star_displayed()
    product.close_the_pop_up()
