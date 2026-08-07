import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.cart_page import CartPage


class ProductsPage:
    """Страница со списком товаров."""

    def __init__(self, driver):
        """
        :param driver: экземпляр WebDriver
        :type driver: selenium.webdriver.remote.webdriver.WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Добавить рюкзак в корзину")
    def add_backpack(self) -> None:
        """Добавляет Sauce Labs Backpack."""
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-sauce-labs-backpack")
            )
        ).click()

    @allure.step("Добавить футболку в корзину")
    def add_tshirt(self) -> None:
        """Добавляет Sauce Labs Bolt T-Shirt."""
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
            )
        ).click()

    @allure.step("Добавить комбинезон в корзину")
    def add_onesie(self) -> None:
        """Добавляет Sauce Labs Onesie."""
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-sauce-labs-onesie")
            )
        ).click()

    @allure.step("Открыть корзину")
    def open_cart(self) -> CartPage:
        """
        Переходит в корзину.

        :return: объект страницы корзины
        :rtype: CartPage
        """
        self.wait.until(
            EC.element_to_be_clickable(
                (By.CLASS_NAME, "shopping_cart_link")
            )
        ).click()
        return CartPage(self.driver)
