from pages.home_page import HomePage
from pages.menu_page import MenuPage
from pages.login_page import LoginPage
from data.login_data import VALID_LOGIN
def login_with_correct_username(driver):
    
    home = HomePage(driver)
    hamburger = MenuPage(driver)
    login = LoginPage(driver)
    
    home.open_menu()
    hamburger.open_login_page()
    login.enter_username()
    login.enter_password()
    login.easy_login(    
                     VALID_LOGIN["username"],
                     VALID_LOGIN["password"]
    )
    