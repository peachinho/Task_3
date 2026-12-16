import allure

from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage
from urls import BASE_URL, FEED_URL


@allure.feature("Конструктор")
class TestConstructor:
    @allure.title("Переход из ленты по кнопке «Конструктор»")
    def test_open_constructor(self, driver):
        feed = FeedPage(driver)
        feed.open(FEED_URL)
        feed.click_constructor()

        assert ConstructorPage(driver).constructor_is_open()

    @allure.title("Переход из конструктора по кнопке «Лента заказов»")
    def test_open_feed(self, driver):
        page = ConstructorPage(driver)
        page.open(BASE_URL)
        page.click_feed()

        assert FeedPage(driver).feed_is_open()

    @allure.title("В деталях отображается выбранный ингредиент")
    def test_open_ingredient_details(self, driver):
        page = ConstructorPage(driver)
        page.open(BASE_URL)
        name = page.bun_name()
        page.click_bun()

        assert page.ingredient_name() == name

    @allure.title("Крестик закрывает окно с деталями ингредиента")
    def test_close_ingredient_details(self, driver):
        page = ConstructorPage(driver)
        page.open(BASE_URL)
        page.click_bun()
        page.close_modal()

        assert page.modal_is_closed()

    @allure.title("Добавление соуса увеличивает его счётчик на один")
    def test_add_sauce_increases_counter(self, driver):
        page = ConstructorPage(driver)
        page.open(BASE_URL)
        before = page.sauce_count()
        page.add_sauce()

        assert page.sauce_count() == before + 1

    @allure.title("Пользователь получает номер оформленного заказа")
    def test_place_order(self, logged_in_page):
        logged_in_page.place_order()

        assert logged_in_page.order_number() > 0
