from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class AddressPage(BasePage):
    TO_PAYMENT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "To Payment button")
    FULLNAME = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("Full Name* input field")'
    )
    ADDRESSLINE_1 = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("Address Line 1* input field")'
    )
    ADDRESSLINE_2 = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("Address Line 2 input field")'
    )
    CITY = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("City* input field")'
    )
    STATE = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("State/Region input field")'
    )
    ZIPCODE = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("Zip Code* input field")'
    )
    COUNTRY = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("Country* input field")'
    )

    def enter_fullname(self, fullname):
        self.send_keys(self.FULLNAME, fullname)

    def enter_address_line_1(self, address1):
        self.send_keys(self.ADDRESSLINE_1, address1)

    def enter_address_line_2(self, address2):
        self.send_keys(self.ADDRESSLINE_2, address2)

    def entercity_type(self, entercity):
        self.send_keys(self.CITY, entercity)

    def enterstate_type(self, enterstate):
        self.send_keys(self.STATE, enterstate)

    def enter_zipcode(self, enterzip):
        self.send_keys(self.ZIPCODE, enterzip)

    def enter_country(self, entercountry):
        self.send_keys(self.COUNTRY, entercountry)

    def click_to_pay(self):
        self.click(self.TO_PAYMENT_BUTTON)

    def fill_form_and_continue(
        self, fullname, address1, address2, entercity,
        enterstate, enterzip, entercountry
    ):
        self.enter_fullname(fullname)
        self.enter_address_line_1(address1)
        self.enter_address_line_2(address2)
        self.entercity_type(entercity)
        self.enterstate_type(enterstate)
        self.enter_zipcode(enterzip)
        self.enter_country(entercountry)
        self.click_to_pay()
