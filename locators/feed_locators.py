from selenium.webdriver.common.by import By


class FeedLocators:
    TITLE = (By.XPATH, "//h1[text()='Лента заказов']")
    FIRST_ORDER = (By.CSS_SELECTOR, 'a[href^="/feed/"] .text_type_digits-default')
    MODAL_NUMBER = (By.CSS_SELECTOR, '[class*="Modal_orderBox"] > p.text_type_digits-default')
    TOTAL = (By.XPATH, "//p[contains(., 'Выполнено за все время')]/following-sibling::p")
    TODAY = (By.XPATH, "//p[contains(., 'Выполнено за сегодня')]/following-sibling::p")
    IN_PROGRESS = (By.CSS_SELECTOR, 'ul[class*="OrderFeed_orderListReady"]')

    @staticmethod
    def order_number(number):
        return By.XPATH, f"//a[starts-with(@href, '/feed/')]//p[text()='#{number:06d}']"
