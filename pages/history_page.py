from locators.account_locators import HistoryLocators
from pages.base_page import BasePage
from urls import HISTORY_URL


class HistoryPage(BasePage):
    def history_is_open(self):
        return self.is_open(HISTORY_URL, HistoryLocators.ACTIVE_HISTORY)

    def last_order_number(self):
        return int(self.text(HistoryLocators.ORDER_NUMBER).lstrip("#"))
