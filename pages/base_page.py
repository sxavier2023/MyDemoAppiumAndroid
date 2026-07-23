from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def find_all(self, locator):
       self.wait.until(EC.visibility_of_element_located(locator))
       return self.driver.find_elements(*locator)
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        
    def click(self, locator):
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()
    def get_text(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text
    def is_displayed(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).is_displayed()
    def find(self,locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )
    def send_keys(self, locator, value):
        element = self.find(locator)
        element.clear()
        element.send_keys(value)

        
        