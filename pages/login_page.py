import allure

from locators.auth_locators import LoginLocators
from pages.base_page import BasePage
from urls import LOGIN_URL


class LoginPage(BasePage):
    def login(self, user):
        with allure.step("Войти в аккаунт"):
            self.open(LOGIN_URL)
            self.fill(LoginLocators.EMAIL, user["email"])
            self.fill(LoginLocators.PASSWORD, user["password"])
            self.click(LoginLocators.LOGIN)

    @allure.step("Нажать «Восстановить пароль»")
    def click_forgot_password(self):
        self.click(LoginLocators.FORGOT_PASSWORD)

    def login_form_is_open(self):
        return self.is_open(LOGIN_URL, LoginLocators.LOGIN)
