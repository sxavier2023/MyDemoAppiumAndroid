from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class PaymentPage(BasePage):
    FULLNAME = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("Full Name* input field")'
    )
    CARDNUMBER = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("Card Number* input field")'
    )
    EXPIRATION_DATE = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("Expiration Date* input field")'
    )
    SECURITYCODE = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("Security Code* input field")'
    )
    CHECKBOX = (AppiumBy.ACCESSIBILITY_ID, "checkbox for My billing address is the same as my shipping address.")
    REVIEWORDER = (AppiumBy.ACCESSIBILITY_ID, "Review Order button")

    def enter_fullname(self, fullname):
        self.send_keys(self.FULLNAME, fullname)

    def enter_cardnumber(self, cardnumber):
        self.send_keys(self.CARDNUMBER, cardnumber)

    def enter_card_date(self, expirydate):
        self.send_keys(self.EXPIRATION_DATE, expirydate)

    def enter_ccv_code(self, ccvcode):
        self.send_keys(self.SECURITYCODE, ccvcode)

    def click_review(self):
        self.click(self.REVIEWORDER)

    def complete_form_click(self, fullname, cardnumber, expirydate, ccvcode):
        self.enter_fullname(fullname)
        self.enter_cardnumber(cardnumber)
        self.enter_card_date(expirydate)
        self.enter_ccv_code(ccvcode)
        self.click_review()
