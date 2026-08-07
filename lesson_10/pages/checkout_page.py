import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    """Страница оформления заказа."""

    def __init__(self, driver):
        """
        :param driver: экземпляр WebDriver
        :type driver: selenium.webdriver.remote.webdriver.WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step(
            "Заполнить форму данными: "
            "{first_name} {last_name},индекс {postal_code}")
    def fill_form(
        self,
        first_name: str,
        last_name: str,
        postal_code: str,
    ) -> None:
        """
        Заполняет поля имени, фамилии и индекса и нажимает Continue.

        :param first_name: имя
        :param last_name: фамилия
        :param postal_code: почтовый индекс
        :type first_name: str
        :type last_name: str
        :type postal_code: str
        :return: None
        """
        self.wait.until(
            EC.visibility_of_element_located((By.ID, "first-name"))
        )
        self.driver.find_element(By.ID, "first-name").send_keys(first_name)
        self.driver.find_element(By.ID, "last-name").send_keys(last_name)
        self.driver.find_element(By.ID, "postal-code").send_keys(postal_code)
        self.wait.until(
            EC.element_to_be_clickable((By.ID, "continue"))
        ).click()

    @allure.step("Получить итоговую сумму заказа")
    def get_total(self) -> str:
        """
        Возвращает текст с итоговой суммой заказа.

        :return: строка с общей суммой
        :rtype: str
        """
        return self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "summary_total_label")
            )
        ).text
