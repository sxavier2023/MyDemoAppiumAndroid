from appium import webdriver
from appium.options.android import UiAutomator2Options

def get_driver():
    options = UiAutomator2Options()
    
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = "Android"
    #options.udid = "GQO7OJWSI7O789XS"
    
    options.app_package = "com.saucelabs.mydemoapp.rn"
    options.app_activity = ".MainActivity"
    
    options.no_reset = False
    
    driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )
    driver.implicitly_wait(10)
    
    return driver