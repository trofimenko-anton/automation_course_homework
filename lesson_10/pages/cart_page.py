import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.checkout_page import CheckoutPage


class CartPage:
    """Страница корзины."""

    def __init__(self, driver):
        """
        :param driver: экземпляр WebDriver
        :type driver: selenium.webdriver.remote.webdriver.WebDriver
        """
        self.driver = driver

    @allure.step("Перейти к оформлению заказа")
    def checkout(self) -> CheckoutPage:
        """
        Нажимает кнопку Checkout и возвращает страницу оформления.

        :return: объект страницы CheckoutPage
        :rtype: CheckoutPage
        """
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        ).click()
        return CheckoutPage(self.driver)
