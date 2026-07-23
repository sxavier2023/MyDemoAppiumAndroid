from pages.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy

class MenuPage(BasePage):

    CATALOGUE = (AppiumBy.ACCESSIBILITY_ID, "menu item catalog")
    WEBVIEW = (AppiumBy.ACCESSIBILITY_ID, "menu item webview")
    QRGENERATE = (AppiumBy.ACCESSIBILITY_ID, "menu item qr code scanner")
    GEOLOC = (AppiumBy.ACCESSIBILITY_ID, "menu item geo location")
    DRAWING = (AppiumBy.ACCESSIBILITY_ID, "menu item drawing")
    ABOUT = (AppiumBy.ACCESSIBILITY_ID, "menu item about")
    RESETAPP = (AppiumBy.ACCESSIBILITY_ID, "menu item reset app")
    FINGERPRINT = (AppiumBy.ACCESSIBILITY_ID, "menu item biometrics")
    LOGOUT = (AppiumBy.ACCESSIBILITY_ID, "menu item log out")
    SIDE_LOGIN = (AppiumBy.ACCESSIBILITY_ID, "Login button")
    APICALLS = (AppiumBy.ACCESSIBILITY_ID, "menu item api calls")
    SAUCEWEBVIDEO = (AppiumBy.ACCESSIBILITY_ID, "menu item sauce bot video")
    
    
    def open_login_page(self):
        self.click(self.SIDE_LOGIN)
    def open_webview(self):
            self.click(self.WEBVIEW)
    def open_qr_code(self):
            self.click(self.QRGENERATE)
    def open_drawing(self):
            self.click(self.DRAWING)
    def open_about_page(self):
        self.click(self.ABOUT)
    def open_reset_page(self):
            self.click(self.RESETAPP)
    def open_logout_page(self):
            self.click(self.LOGOUT)
    def open_api_calls(self):
        self.click(self.APICALLS)
    def open_sauce_youtube_video(self):
            self.click(self.SAUCEWEBVIDEO)
            
            
