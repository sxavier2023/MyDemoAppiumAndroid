from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

def test_delete_from_the_cart(driver):
    home = HomePage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)
    
    home.open_product(2)
    product.increase_quantity()
    product.increase_quantity()
    product.add_to_cart()
    product.open_cart()
    cart.increase_quantity()
    cart.increase_quantity()
    cart.increase_quantity()
    cart.decrease_quantity()

    cart.remove_product()
    assert cart.cart_is_empty()
    cart.go_to_shopping()
    