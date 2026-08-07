import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.products_page import ProductsPage


class LoginPage:
    """Страница авторизации."""

    def __init__(self, driver):
        """
        :param driver: экземпляр WebDriver
        :type driver: selenium.webdriver.remote.webdriver.WebDriver
        """
        self.driver = driver

    @allure.step("Открыть страницу логина")
    def open(self) -> None:
        """Открывает страницу https://www.saucedemo.com/."""
        self.driver.get("https://www.saucedemo.com/")

    @allure.step("Войти как пользователь {username}")
    def login(self, username: str, password: str) -> ProductsPage:
        """
        Вводит учётные данные и нажимает Login.

        :param username: имя пользователя
        :param password: пароль
        :type username: str
        :type password: str
        :return: страница с товарами
        :rtype: ProductsPage
        """
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        )
        self.driver.find_element(By.ID, "user-name").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()
        return ProductsPage(self.driver)
