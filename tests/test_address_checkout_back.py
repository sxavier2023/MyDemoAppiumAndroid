from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.login_page import LoginPage
from pages.address_page import AddressPage
from pages.payment_page import PaymentPage
from pages.place_order_page import PlaceOrderPage
from pages.checkout_complete_page import CheckoutCompletePage
from pages.cart_page import CartPage
from data.login_data import VALID_LOGIN
from data.address_data import VALID_ADDRESS
from data.payment_data import VALID_PAYMENT


def test_address_payment_confirm_back(driver):
    home = HomePage(driver)
    product = ProductPage(driver)
    login = LoginPage(driver)
    address = AddressPage(driver)
    pay = PaymentPage(driver)
    order = PlaceOrderPage(driver)
    complete = CheckoutCompletePage(driver)
    cart = CartPage(driver)

    home.open_product(0)
    product.choose_red()
    product.increase_quantity()
    product.increase_quantity()
    product.click_add_to_cart()
    product.open_cart()
    cart.proceed_to_checkout()
    login.easy_login(
        VALID_LOGIN["username"],
        VALID_LOGIN["password"]
    )
    address.fill_form_and_continue(
        VALID_ADDRESS["fullname"],
        VALID_ADDRESS["address1"],
        VALID_ADDRESS["address2"],
        VALID_ADDRESS["city"],
        VALID_ADDRESS["state"],
        VALID_ADDRESS["zipcode"],
        VALID_ADDRESS["country"]
    )
    pay.complete_form_click(
        VALID_PAYMENT["fullname"],
        VALID_PAYMENT["cardnumber"],
        VALID_PAYMENT["expirydate"],
        VALID_PAYMENT["cvv"]
    )
    pay.click_review()
    
    order.click_place_order()

    assert complete.order_successful()

    complete.continue_shopping()
