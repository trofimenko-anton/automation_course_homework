import pytest
from selenium import webdriver
from pages.calculator_page import CalculatorPage


@pytest.fixture
def chrome_browser():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def test_calculator(chrome_browser):

    calc = CalculatorPage(chrome_browser)

    calc.open()
    calc.set_delay("45")

    calc.click_button("7")
    calc.click_button("+")
    calc.click_button("8")
    calc.click_button("=")

    assert calc.get_result() == "15"
