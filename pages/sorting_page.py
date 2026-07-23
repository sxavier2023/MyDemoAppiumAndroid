from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class SortingPage(BasePage):

    SORT_POP_UP = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().className("android.view.ViewGroup").instance(3)'
    )

    BY_NAME_ASCENDING = (
        AppiumBy.ACCESSIBILITY_ID,
        "nameAsc"
    )

    BY_NAME_DESCENDING = (
        AppiumBy.ACCESSIBILITY_ID,
        "nameDesc"
    )

    BY_PRICE_ASCENDING = (
        AppiumBy.ACCESSIBILITY_ID,
        "priceAsc"
    )

    BY_PRICE_DESCENDING = (
        AppiumBy.ACCESSIBILITY_ID,
        "priceDesc"
    )

    FIRST_PRODUCT_NAME = (
        AppiumBy.XPATH,
        '(//android.widget.TextView[@content-desc="store item text"])[1]'
    )

    FIRST_PRODUCT_PRICE = (
        AppiumBy.XPATH,
        '(//android.widget.TextView[@content-desc="store item price"])[1]'
    )

    def sorting_pop_up_is_open(self):
        return self.is_displayed(self.SORT_POP_UP)

    def sort_name_ascending(self):
        self.click(self.BY_NAME_ASCENDING)

    def sort_name_descending(self):
        self.click(self.BY_NAME_DESCENDING)

    def sort_price_ascending(self):
        self.click(self.BY_PRICE_ASCENDING)

    def sort_price_descending(self):
        self.click(self.BY_PRICE_DESCENDING)

    def get_first_product_name(self):
        return self.get_text(self.FIRST_PRODUCT_NAME)

    def get_first_product_price(self):
        return self.get_text(self.FIRST_PRODUCT_PRICE)