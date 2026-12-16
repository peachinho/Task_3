import allure

from locators.auth_locators import ForgotPasswordLocators
from pages.base_page import BasePage
from urls import FORGOT_PASSWORD_URL


class ForgotPasswordPage(BasePage):
    def recovery_form_is_open(self):
        return self.is_open(FORGOT_PASSWORD_URL, ForgotPasswordLocators.RESTORE)

    def request_code(self, email):
        with allure.step("Ввести почту и нажать «Восстановить»"):
            self.fill(ForgotPasswordLocators.EMAIL, email)
            self.click(ForgotPasswordLocators.RESTORE)
