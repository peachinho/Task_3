import allure

from locators.account_locators import ProfileLocators
from pages.base_page import BasePage
from urls import PROFILE_URL


class ProfilePage(BasePage):
    def profile_email(self):
        self.is_open(PROFILE_URL, ProfileLocators.EMAIL)
        return self.find_visible(ProfileLocators.EMAIL).get_attribute("value")

    @allure.step("Открыть историю заказов")
    def click_history(self):
        self.click(ProfileLocators.HISTORY)

    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.click(ProfileLocators.LOGOUT)
