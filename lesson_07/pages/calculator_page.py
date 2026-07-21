from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 45)

    def open(self):
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

    def set_delay(self, delay):
        field = self.driver.find_element(By.ID, "delay")
        field.clear()
        field.send_keys(delay)

    def click_button(self, value):
        self.driver.find_element(
            By.XPATH, f"//span[text()='{value}']"
        ).click()

    def get_result(self):
        screen = self.driver.find_element(By.CLASS_NAME, "screen")
        old_text = screen.text
        self.wait.until(
            lambda d: screen.text != old_text
        )
        return screen.text
