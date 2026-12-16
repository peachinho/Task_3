from selenium import webdriver


class DriverFactory:
    @staticmethod
    def get_driver(browser):
        if browser == "chrome":
            options = webdriver.ChromeOptions()
            options.add_argument("--headless=new")
            return webdriver.Chrome(options=options)
        if browser == "firefox":
            options = webdriver.FirefoxOptions()
            options.add_argument("-headless")
            return webdriver.Firefox(options=options)
        raise ValueError(f"Неизвестный браузер: {browser}")
