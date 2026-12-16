import allure

from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage
from pages.reset_password_page import ResetPasswordPage
from urls import FORGOT_PASSWORD_URL, LOGIN_URL


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:
    @allure.title("Ссылка «Восстановить пароль» открывает форму восстановления")
    def test_open_recovery_form(self, driver):
        login = LoginPage(driver)
        login.open(LOGIN_URL)
        login.click_forgot_password()

        assert ForgotPasswordPage(driver).recovery_form_is_open()

    @allure.title("После отправки почты открывается форма ввода кода")
    def test_request_reset_code(self, driver, user):
        recovery = ForgotPasswordPage(driver)
        recovery.open(FORGOT_PASSWORD_URL)
        recovery.request_code(user["email"])

        assert ResetPasswordPage(driver).code_field_is_visible()

    @allure.title("Клик по значку показа пароля подсвечивает поле")
    def test_show_password_activates_field(self, driver, user):
        recovery = ForgotPasswordPage(driver)
        recovery.open(FORGOT_PASSWORD_URL)
        recovery.request_code(user["email"])
        reset = ResetPasswordPage(driver)
        reset.click_show_password()

        assert reset.password_is_active()
