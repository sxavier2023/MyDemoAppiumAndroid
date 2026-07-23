from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.login_page import LoginPage

def test_add_another_color_and_checkout(driver):
    home = HomePage(driver)
    cart = CartPage(driver)
    product = ProductPage(driver)
    login = LoginPage(driver)
    
    home.open_product(0)
    product.choose_red()
    product.increase_quantity()
    product.increase_quantity()
    product.click_add_to_cart()
    product.open_cart()
    cart.proceed_to_checkout()
    login.easy_login("bob@example.com","10203040")
    
    
    
    