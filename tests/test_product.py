from pages.home_page import HomePage
from pages.product_page import ProductPage


def test_all_product_titles(driver):

    home = HomePage(driver)
    product = ProductPage(driver)
    
    products = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Fleece Jacket",
        "Sauce Labs Onesie",
        "Test.allTheThings() T-Shirt"
    ]

    for index, expected_title in enumerate(products):
        home.open_product(index)

        actual_title = product.get_product_title()
        print(f"Expected: {expected_title}")
        print(f"Actual: {actual_title}")

        assert actual_title == expected_title

        driver.back()