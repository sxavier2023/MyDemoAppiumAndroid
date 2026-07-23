from pages.home_page import HomePage
from pages.sorting_page import SortingPage


def test_sorting_by_name_price(driver):

    home = HomePage(driver)
    sort = SortingPage(driver)

    # Name A-Z
    home.open_sort()
    assert sort.sorting_pop_up_is_open()

    sort.sort_name_ascending()
    assert sort.get_first_product_name() == "Sauce Labs Backpack"

    # Name Z-A
    home.open_sort()
    sort.sort_name_descending()
    assert sort.get_first_product_name() == "Test.allTheThings() T-Shirt"

    # Price Low-High
    home.open_sort()
    sort.sort_price_ascending()
    assert sort.get_first_product_price() == "$7.99"

    # Price High-Low
    home.open_sort()
    sort.sort_price_descending()
    assert sort.get_first_product_price() == "$49.99"