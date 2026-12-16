import allure

from locators.constructor_locators import ConstructorLocators
from pages.base_page import BasePage
from urls import BASE_URL


class ConstructorPage(BasePage):
    def constructor_is_open(self):
        return self.is_open(f"{BASE_URL}/", ConstructorLocators.TITLE)

    def wait_for_login(self):
        self.find_visible(ConstructorLocators.PLACE_ORDER)

    def bun_name(self):
        return self.text(ConstructorLocators.BUN_NAME)

    @allure.step("Открыть карточку булки")
    def click_bun(self):
        self.click(ConstructorLocators.BUN)

    def ingredient_name(self):
        return self.text(ConstructorLocators.INGREDIENT_DETAILS)

    def sauce_count(self):
        return int(self.text(ConstructorLocators.SAUCE_COUNTER))

    @allure.step("Перетащить соус в конструктор")
    def add_sauce(self):
        self.drag_and_drop(ConstructorLocators.SAUCE, ConstructorLocators.BASKET)

    @allure.step("Собрать бургер и нажать «Оформить заказ»")
    def place_order(self):
        self.drag_and_drop(ConstructorLocators.BUN, ConstructorLocators.BASKET)
        self.add_sauce()
        self.click(ConstructorLocators.PLACE_ORDER)

    @allure.step("Получить номер оформленного заказа")
    def order_number(self):
        # Пока сервер обрабатывает запрос, в окне отображается 9999.
        def actual_number(_):
            number = self.text(ConstructorLocators.ORDER_NUMBER)
            if number.isdigit() and number != "9999":
                return int(number)

        return self.wait.until(actual_number)

    def complete_order(self):
        self.place_order()
        number = self.order_number()
        self.close_modal()
        return number
