from uuid import uuid4

import pytest
import requests

from driver_factory import DriverFactory
from pages.constructor_page import ConstructorPage
from pages.login_page import LoginPage
from urls import REGISTER_URL, USER_URL


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = DriverFactory.get_driver(request.param)
    try:
        browser.set_window_size(1440, 1000)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def user():
    data = {
        "email": f"burger-{uuid4().hex}@example.org",
        "password": uuid4().hex,
        "name": "Тестер",
    }
    response = requests.post(REGISTER_URL, json=data, timeout=20)
    response.raise_for_status()
    headers = {"Authorization": response.json()["accessToken"]}
    yield data
    deleted = requests.delete(USER_URL, headers=headers, timeout=20)
    deleted.raise_for_status()


@pytest.fixture
def logged_in_page(driver, user):
    LoginPage(driver).login(user)
    page = ConstructorPage(driver)
    page.wait_for_login()
    return page
