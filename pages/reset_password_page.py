import allure

from locators.auth_locators import ResetPasswordLocators
from pages.base_page import BasePage
from urls import RESET_PASSWORD_URL


class ResetPasswordPage(BasePage):
    def code_field_is_visible(self):
        return self.is_open(RESET_PASSWORD_URL, ResetPasswordLocators.CODE)

    @allure.step("Нажать на значок показа пароля")
    def click_show_password(self):
        self.click(ResetPasswordLocators.SHOW_PASSWORD)

    def password_is_active(self):
        return self.find_visible(ResetPasswordLocators.ACTIVE_PASSWORD).is_displayed()
