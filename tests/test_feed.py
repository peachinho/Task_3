import allure

from pages.feed_page import FeedPage
from pages.history_page import HistoryPage
from pages.profile_page import ProfilePage
from urls import FEED_URL


@allure.feature("Лента заказов")
class TestFeed:
    @allure.title("В окне заказа отображается номер выбранного заказа")
    def test_open_order_details(self, driver):
        feed = FeedPage(driver)
        feed.open(FEED_URL)
        number = feed.first_order_number()
        feed.click_order(number)

        assert feed.modal_order_number() == number

    @allure.title("Заказ из личной истории есть в общей ленте")
    def test_history_order_in_feed(self, driver, logged_in_page):
        number = logged_in_page.complete_order()
        logged_in_page.click_account()
        ProfilePage(driver).click_history()
        history = HistoryPage(driver)
        history_number = history.last_order_number()
        history.click_feed()

        assert history_number == number and FeedPage(driver).has_order(history_number)

    @allure.title("После заказа растёт счётчик за всё время")
    def test_total_count_increases(self, driver, logged_in_page):
        feed = FeedPage(driver)
        logged_in_page.click_feed()
        before = feed.total_count()
        feed.click_constructor()
        logged_in_page.complete_order()
        logged_in_page.click_feed()

        assert feed.total_increased(before)

    @allure.title("После заказа растёт счётчик за сегодня")
    def test_today_count_increases(self, driver, logged_in_page):
        feed = FeedPage(driver)
        logged_in_page.click_feed()
        before = feed.today_count()
        feed.click_constructor()
        logged_in_page.complete_order()
        logged_in_page.click_feed()

        assert feed.today_increased(before)

    @allure.title("Номер нового заказа появляется в колонке «В работе»")
    def test_new_order_in_progress(self, driver, logged_in_page):
        feed = FeedPage(driver)
        feed.watch_orders_in_progress()
        logged_in_page.place_order()
        number = logged_in_page.order_number()

        assert feed.was_in_progress(number)
