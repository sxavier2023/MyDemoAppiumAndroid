from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


def test_cart(driver):

    home = HomePage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)

    home.open_product(0)

    product.click_add_to_cart()

    assert home.get_cart_badge_count() == "1"

    home.open_cart()

    assert cart.is_product_displayed()

    cart.remove_product()

    assert cart.cart_is_empty()