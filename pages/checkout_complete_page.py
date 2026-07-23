from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    CONTINUESHOPPING = (AppiumBy.ACCESSIBILITY_ID, "Continue Shopping button")

    def order_successful(self):
        return self.is_displayed(self.CONTINUESHOPPING)

    def continue_shopping(self):
        self.click(self.CONTINUESHOPPING)
