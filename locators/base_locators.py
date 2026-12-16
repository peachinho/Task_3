from selenium.webdriver.common.by import By


class BaseLocators:
    CONSTRUCTOR = (By.CSS_SELECTOR, 'header li a[href="/"]')
    FEED = (By.CSS_SELECTOR, 'header a[href="/feed"]')
    ACCOUNT = (By.CSS_SELECTOR, 'header a[href="/account"]')
    MODAL = (By.CSS_SELECTOR, 'section[class*="Modal_modal_opened"]')
    CLOSE_MODAL = (By.CSS_SELECTOR, 'section[class*="Modal_modal_opened"] button')
