from selenium.webdriver.common.by import By


class ConstructorLocators:
    TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")
    BUN = (By.XPATH, "//h2[text()='Булки']/following-sibling::ul[1]/a[1]")
    BUN_NAME = (By.XPATH, BUN[1] + "/p")
    SAUCE = (By.XPATH, "//h2[text()='Соусы']/following-sibling::ul[1]/a[1]")
    SAUCE_COUNTER = (By.XPATH, SAUCE[1] + "//p[contains(@class, 'counter_counter__num')]")
    BASKET = (By.CSS_SELECTOR, 'section[class*="BurgerConstructor_basket"] ul')
    INGREDIENT_DETAILS = (By.XPATH, "//h2[text()='Детали ингредиента']/following-sibling::p")
    PLACE_ORDER = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER = (By.CSS_SELECTOR, '[class*="Modal_modal_opened"] h2.text_type_digits-large')
