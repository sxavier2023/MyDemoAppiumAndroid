from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage



class HomePage(BasePage):

    MENU = (AppiumBy.ACCESSIBILITY_ID, "open menu")
    CART = (AppiumBy.ACCESSIBILITY_ID, "cart badge")
    SORT = (AppiumBy.ACCESSIBILITY_ID, "sort button")
    HOME_SCREEN = (AppiumBy.ACCESSIBILITY_ID,"container header")

    PRODUCTS = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("store item")'
    )
    
    LAST_PRODUCT = (
        AppiumBy.XPATH,
        '//android.widget.TextView[@text="Test.allTheThings() T-Shirt"]'
    )


    def get_cart_badge_count(self):
     badge = self.find(self.CART)
     children = badge.find_elements(
        AppiumBy.CLASS_NAME,
        "android.widget.TextView"
    )

     if children:
        return children[0].text

     return "0"
   
    def __init__(self, driver):
        super().__init__(driver)

    def scroll_to_product(self, product_name):
        self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            f'new UiScrollable(new UiSelector().scrollable(true))'
            f'.scrollIntoView(new UiSelector().text("{product_name}"))'
        )

    def open_menu(self):
        self.click(self.MENU)

    def open_cart(self):
        self.click(self.CART)

    def open_sort(self):
        self.click(self.SORT)

    def get_product_count(self):
        return len(self.get_products())

    def open_product(self, index):
        self.get_products()[index].click()

    def is_last_product_displayed(self):
        return self.is_displayed(self.LAST_PRODUCT)
    
    def get_products(self):
        return self.find_all(self.PRODUCTS)
    
    def is_home_loaded(self):
        return self.is_displayed(self.HOME_SCREEN)
    
    