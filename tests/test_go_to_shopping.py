from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


def test_continue_shopping_from_empty_cart(driver):
    home = HomePage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)
    
    home.open_cart()
    assert cart.cart_is_empty()
    cart.go_to_shopping()
    home.open_product(0)

    product.click_add_to_cart()

    product.open_cart()

    assert cart.is_product_displayed()

    cart.remove_product()
    assert cart.cart_is_empty()
  