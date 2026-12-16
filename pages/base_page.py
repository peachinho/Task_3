import allure
from selenium.common.exceptions import ElementClickInterceptedException, StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

from locators.base_locators import BaseLocators


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver, 20, ignored_exceptions=(StaleElementReferenceException, ElementClickInterceptedException)
        )

    def open(self, url):
        self.driver.get(url)

    def find_visible(self, locator):
        return self.wait.until(ec.visibility_of_element_located(locator))

    def text(self, locator):
        return self.find_visible(locator).text

    def click(self, locator):
        def click_element(driver):
            element = ec.element_to_be_clickable(locator)(driver)
            if not element:
                return False
            element.click()
            return True

        self.wait.until(click_element)

    def fill(self, locator, value):
        field = self.find_visible(locator)
        field.clear()
        field.send_keys(value)

    def is_open(self, url, locator):
        self.wait.until(ec.url_to_be(url))
        return self.find_visible(locator).is_displayed()

    def drag_and_drop(self, source, target):
        # Firefox не всегда передаёт события HTML5 при перетаскивании через ActionChains.
        self.execute_script("""
            const [source, target] = arguments;
            const dataTransfer = new DataTransfer();
            function drag(element, event) {
                element.dispatchEvent(new DragEvent(event, {
                    bubbles: true, cancelable: true, dataTransfer
                }));
            }
            drag(source, 'dragstart');
            drag(target, 'dragenter');
            drag(target, 'dragover');
            drag(target, 'drop');
            drag(source, 'dragend');
        """, self.find_visible(source), self.find_visible(target))

    @allure.step("Перейти в конструктор")
    def click_constructor(self):
        self.click(BaseLocators.CONSTRUCTOR)

    @allure.step("Открыть ленту заказов")
    def click_feed(self):
        self.click(BaseLocators.FEED)

    @allure.step("Перейти в личный кабинет")
    def click_account(self):
        self.click(BaseLocators.ACCOUNT)

    @allure.step("Закрыть окно по крестику")
    def close_modal(self):
        self.click(BaseLocators.CLOSE_MODAL)

    def modal_is_closed(self):
        return self.wait.until(ec.invisibility_of_element_located(BaseLocators.MODAL))

    def open_new_tab(self, url):
        self.driver.switch_to.new_window("tab")
        self.open(url)

    def switch_to_tab(self, index):
        self.driver.switch_to.window(self.driver.window_handles[index])

    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)
