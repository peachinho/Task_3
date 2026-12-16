from selenium.webdriver.common.by import By


class ProfileLocators:
    EMAIL = (By.CSS_SELECTOR, 'main input[name="name"]')
    HISTORY = (By.CSS_SELECTOR, 'a[href="/account/order-history"]')
    LOGOUT = (By.XPATH, "//button[text()='Выход']")


class HistoryLocators:
    ACTIVE_HISTORY = (By.CSS_SELECTOR, 'a[href="/account/order-history"][aria-current="page"]')
    ORDER_NUMBER = (By.CSS_SELECTOR, 'a[href^="/account/order-history/"] .text_type_digits-default')
