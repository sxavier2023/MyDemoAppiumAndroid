from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CartPage(BasePage):
    
    def __init__(self, driver):
       super().__init__(driver)
       
    ADDED_ITEM = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("product row").instance(0)')
    FINAL_PRICE = (AppiumBy.ACCESSIBILITY_ID,"checkout footer")
    REMOVE_BUTTON =  (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("remove item").instance(0)')  
    CHECKOUT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Proceed To Checkout button")
    EMPTY_MESSAGE =  (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Oh no! Your cart is empty. Fill it up with swag to complete your purchase.")')
    GoToShopping = (AppiumBy.ACCESSIBILITY_ID,'Go Shopping button')
    
    Plus_Button = (
        AppiumBy.ACCESSIBILITY_ID,
        "counter plus button"
    )
    Minus_button = (
        AppiumBy.ACCESSIBILITY_ID,
        "counter minus button"
    )
    def increase_quantity(self):
        return self.click(self.Plus_Button)
    def decrease_quantity(self):
        return self.click(self.Minus_button)
    def get_product_price(self):
        return self.get_text(self.FINAL_PRICE)

    def remove_product(self):
        self.click(self.REMOVE_BUTTON)

    def proceed_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)

    def is_product_displayed(self):
        return self.is_displayed(self.ADDED_ITEM)

    def cart_is_empty(self):
        return self.is_displayed(self.EMPTY_MESSAGE)
    
    def go_to_shopping(self):
        self.click(self.GoToShopping)
    
        
        