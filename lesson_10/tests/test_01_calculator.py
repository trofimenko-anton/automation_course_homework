import allure
from pages.calculator_page import CalculatorPage


@allure.title("Проверка работы медленного калькулятора")
@allure.description(
    "Тест вычисляет 7+8 и ожидает результат 15 с задержкой 45 секунд."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.NORMAL)
def test_calculator(chrome_browser):
    calc = CalculatorPage(chrome_browser)

    with allure.step("Открыть страницу и задать задержку"):
        calc.open()
        calc.set_delay("45")

    with allure.step("Выполнить вычисление 7+8="):
        calc.click_button("7")
        calc.click_button("+")
        calc.click_button("8")
        calc.click_button("=")

    with allure.step("Проверить, что результат равен 15"):
        assert calc.get_result() == "15"
