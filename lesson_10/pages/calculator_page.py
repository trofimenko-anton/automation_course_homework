import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:
    """
    Страница медленного калькулятора.
    Позволяет установить задержку, нажимать кнопки и получать результат.
    """

    def __init__(self, driver):
        """
        :param driver: экземпляр WebDriver
        :type driver: selenium.webdriver.remote.webdriver.WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 45)

    @allure.step("Открыть страницу калькулятора")
    def open(self) -> None:
        """Открывает страницу медленного калькулятора."""
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

    @allure.step("Установить задержку {delay} секунд")
    def set_delay(self, delay: str) -> None:
        """
        Устанавливает время задержки перед вычислением.

        :param delay: строка с количеством секунд
        :type delay: str
        :return: None
        """
        field = self.driver.find_element(By.ID, "delay")
        field.clear()
        field.send_keys(delay)

    @allure.step("Нажать кнопку '{value}'")
    def click_button(self, value: str) -> None:
        """
        Нажимает кнопку с заданным текстом.

        :param value: текст на кнопке (цифра или оператор)
        :type value: str
        :return: None
        """
        self.driver.find_element(
            By.XPATH, f"//span[text()='{value}']"
        ).click()

    @allure.step("Получить результат вычисления")
    def get_result(self) -> str:
        """
        Ожидает появления результата на экране и возвращает его.

        :return: текст результата
        :rtype: str
        """
        screen = self.driver.find_element(By.CLASS_NAME, "screen")
        old_text = screen.text
        self.wait.until(lambda d: screen.text != old_text)
        return screen.text
