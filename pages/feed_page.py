import allure

from locators.feed_locators import FeedLocators
from pages.base_page import BasePage
from urls import FEED_URL


class FeedPage(BasePage):
    def feed_is_open(self):
        return self.is_open(FEED_URL, FeedLocators.TITLE)

    def first_order_number(self):
        return int(self.text(FeedLocators.FIRST_ORDER).lstrip("#"))

    @allure.step("Открыть заказ №{number}")
    def click_order(self, number):
        self.click(FeedLocators.order_number(number))

    def modal_order_number(self):
        return int(self.text(FeedLocators.MODAL_NUMBER).lstrip("#"))

    def has_order(self, number):
        return self.find_visible(FeedLocators.order_number(number)).is_displayed()

    def total_count(self):
        return int(self.text(FeedLocators.TOTAL))

    def today_count(self):
        return int(self.text(FeedLocators.TODAY))

    def total_increased(self, before):
        return self.wait.until(lambda _: self.total_count() > before, f"За всё время было {before}")

    def today_increased(self, before):
        return self.wait.until(lambda _: self.today_count() > before, f"За сегодня было {before}")

    @allure.step("Открыть ленту в отдельной вкладке и следить за колонкой «В работе»")
    def watch_orders_in_progress(self):
        self.open_new_tab(FEED_URL)
        column = self.find_visible(FeedLocators.IN_PROGRESS)
        # Заказ бывает в работе меньше секунды, пока открыто окно с номером.
        self.execute_script("""
            const column = arguments[0];
            window.ordersInProgress = [];
            new MutationObserver(() => {
                for (const item of column.children) {
                    window.ordersInProgress.push(Number(item.textContent));
                }
            }).observe(column, {childList: true, subtree: true, characterData: true});
        """, column)
        self.switch_to_tab(0)

    def was_in_progress(self, number):
        self.switch_to_tab(1)
        return self.wait.until(lambda driver: self.execute_script(
            "return window.ordersInProgress.includes(arguments[0])", number
        ))
