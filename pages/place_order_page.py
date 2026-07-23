from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class PlaceOrderPage(BasePage):
    PLACEORDER = (AppiumBy.ACCESSIBILITY_ID, "Place Order button")
    
    def click_place_order(self):
        self.click(self.PLACEORDER)
