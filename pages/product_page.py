from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class ProductPage(BasePage):

    PRODUCT_TITLE = (
        AppiumBy.XPATH,
        '//android.view.ViewGroup[@content-desc="container header"]/android.widget.TextView'
    )

    def get_product_title(self):
        return self.get_text(self.PRODUCT_TITLE)
    CART = (AppiumBy.ACCESSIBILITY_ID, "cart badge")
    PRODUCT_PRICE = (
        AppiumBy.ACCESSIBILITY_ID,
        "product price"
    )
    
    Add_To_Cart = (
        AppiumBy.ACCESSIBILITY_ID,
        "Add To Cart button"
    )
    Plus_Button = (
        AppiumBy.ACCESSIBILITY_ID,
        "counter plus button"
    )
    Minus_button = (
        AppiumBy.ACCESSIBILITY_ID,
        "counter minus button"
    )
    CLOSE_POPUP = (AppiumBy.ACCESSIBILITY_ID, 'Close Modal button')
    STAR_1 = (AppiumBy.ACCESSIBILITY_ID, "review star 1")
    STAR_2 = (AppiumBy.ACCESSIBILITY_ID, "review star 2")
    STAR_3 = (AppiumBy.ACCESSIBILITY_ID, "review star 3")
    STAR_4 = (AppiumBy.ACCESSIBILITY_ID, "review star 4")
    STAR_5 = (AppiumBy.ACCESSIBILITY_ID, "review star 5")
    
    DEFAULT_BLACK = (AppiumBy.ACCESSIBILITY_ID, "black circle")
    BLUE = (AppiumBy.ACCESSIBILITY_ID, "blue circle")
    GRAY = (AppiumBy.ACCESSIBILITY_ID, "gray circle")
    RED = (AppiumBy.ACCESSIBILITY_ID, "red circle")
    
    def get_cart_badge_count(self):
     badge = self.find(self.CART)
     children = badge.find_elements(
        AppiumBy.CLASS_NAME,
        "android.widget.TextView"
    )

     if children:
        return children[0].text

     return "0"    
    def open_cart(self):
        self.click(self.CART)
    def get_price(self):
        return self.get_text(self.PRODUCT_PRICE)
    def add_to_cart(self):
        return self.click(self.Add_To_Cart)
    def increase_quantity(self):
        return self.click(self.Plus_Button)
    def decrease_quantity(self):
        return self.click(self.Minus_button)
    def is_one_star_displayed(self):
        return self.is_displayed(self.STAR_1)
    def is_two_star_displayed(self):
        return self.is_displayed(self.STAR_2)
    def is_three_star_displayed(self):
        return self.is_displayed(self.STAR_3)
    def is_four_star_displayed(self):
        return self.is_displayed(self.STAR_4)
    def is_five_star_displayed(self):
        return self.is_displayed(self.STAR_5)
    
    def click_add_to_cart(self):
        return self.click(self.Add_To_Cart)
    def get_product_name(self):
        return self.get_text(self.PRODUCT_TITLE)
    def get_product_price(self):
        return self.get_text(self.PRODUCT_PRICE)
        
    def choose_black(self):
       return self.click(self.DEFAULT_BLACK)
    def choose_red(self):
       return self.click(self.RED)
    def choose_blue(self):
       return self.click(self.BLUE)
    def choose_gray(self):
       return self.click(self.GRAY)
        
    def close_the_pop_up(self):
        return self.click(self.CLOSE_POPUP)
    
    
    