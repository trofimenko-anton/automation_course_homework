import pytest
from selenium import webdriver
from pages.login_page import LoginPage


@pytest.fixture
def firefox_browser():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()


def test_shop(firefox_browser):
    login_page = LoginPage(firefox_browser)
    login_page.open()
    products = login_page.login("standard_user", "secret_sauce")
    products.add_backpack()
    products.add_tshirt()
    products.add_onesie()
    cart = products.open_cart()
    checkout = cart.checkout()
    checkout.fill_form("Anton", "Trofimenko", "123456")
    total = checkout.get_total()
    assert total == "Total: $58.29"
