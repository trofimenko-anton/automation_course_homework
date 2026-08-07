import allure
from pages.login_page import LoginPage


@allure.title("Покупка товаров в интернет-магазине Saucedemo")
@allure.description(
    "Сквозной тест: логин, добавление трёх товаров в корзину, "
    "оформление заказа и проверка итоговой суммы."
)
@allure.feature("Интернет-магазин")
@allure.severity(allure.severity_level.BLOCKER)
def test_shop(firefox_browser):
    login_page = LoginPage(firefox_browser)

    with allure.step("Авторизация под standard_user"):
        login_page.open()
        products = login_page.login("standard_user", "secret_sauce")

    with allure.step("Добавить три товара в корзину"):
        products.add_backpack()
        products.add_tshirt()
        products.add_onesie()

    with allure.step("Перейти в корзину и начать оформление"):
        cart = products.open_cart()
        checkout = cart.checkout()

    with allure.step("Заполнить форму доставки"):
        checkout.fill_form("Anton", "Trofimenko", "123456")

    with allure.step("Проверить итоговую сумму заказа"):
        total = checkout.get_total()
        assert total == "Total: $58.29"
