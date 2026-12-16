from selenium.webdriver.common.by import By


class LoginLocators:
    EMAIL = (By.CSS_SELECTOR, 'form input[type="text"]')
    PASSWORD = (By.CSS_SELECTOR, 'form input[type="password"]')
    LOGIN = (By.XPATH, "//button[text()='Войти']")
    FORGOT_PASSWORD = (By.CSS_SELECTOR, 'a[href="/forgot-password"]')


class ForgotPasswordLocators:
    EMAIL = (By.CSS_SELECTOR, 'form input[name="name"]')
    RESTORE = (By.XPATH, "//button[text()='Восстановить']")


class ResetPasswordLocators:
    CODE = (By.XPATH, "//label[text()='Введите код из письма']/following-sibling::input")
    SHOW_PASSWORD = (By.CSS_SELECTOR, "form .input__icon")
    ACTIVE_PASSWORD = (By.CSS_SELECTOR, '.input_status_active input[name="Введите новый пароль"]')
