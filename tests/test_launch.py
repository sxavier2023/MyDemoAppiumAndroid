from utils.driver import get_driver

def test_launch_app():
    driver = get_driver()
    
    assert driver.current_package == "com.saucelabs.mydemoapp.rn"
    print("Lauched My Demo")
    driver.quit()