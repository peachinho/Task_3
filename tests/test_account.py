import allure

from pages.history_page import HistoryPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage


@allure.feature("Личный кабинет")
class TestAccount:
    @allure.title("В личном кабинете отображается почта пользователя")
    def test_open_profile(self, driver, logged_in_page, user):
        logged_in_page.click_account()

        assert ProfilePage(driver).profile_email() == user["email"]

    @allure.title("Переход из профиля в историю заказов")
    def test_open_order_history(self, driver, logged_in_page):
        logged_in_page.click_account()
        ProfilePage(driver).click_history()

        assert HistoryPage(driver).history_is_open()

    @allure.title("После выхода из аккаунта открывается форма входа")
    def test_logout(self, driver, logged_in_page):
        logged_in_page.click_account()
        ProfilePage(driver).logout()

        assert LoginPage(driver).login_form_is_open()
