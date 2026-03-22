import pytest
from api.auth_api import AuthAPI
from config.urls import MAIN_PAGE_URL
from data.user_data import UserData
from pages.account_page import AccountPage
from pages.feed_page import FeedPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.reset_password_page import ResetPasswordPage
from utils.driver_factory import create_driver


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")

@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    driver = create_driver(browser)
    driver.maximize_window()
    driver.get(MAIN_PAGE_URL)

    yield driver

    driver.quit()

@pytest.fixture
def registered_user_data():
    user_data = UserData.generate().to_dict()
    response_body = AuthAPI.register_user(user_data).json()

    yield user_data

    AuthAPI.delete_user(headers = {"Authorization": response_body["accessToken"]})

@pytest.fixture
def authorized_user(driver, registered_user_data):
    response_body = AuthAPI.login(registered_user_data).json()
    main_page = MainPage(driver)
    main_page.upload_token_to_session(response_body["accessToken"], response_body["refreshToken"])
    driver.refresh()

@pytest.fixture
def login_page(driver):
    return LoginPage(driver)

@pytest.fixture
def forgot_password_page(driver):
    return ForgotPasswordPage(driver)

@pytest.fixture
def reset_password_page(driver):
    return ResetPasswordPage(driver)

@pytest.fixture
def main_page(driver):
    return MainPage(driver)

@pytest.fixture
def account_page(driver):
    return AccountPage(driver)

@pytest.fixture
def feed_page(driver):
    return FeedPage(driver)

@pytest.fixture
def account_page_opened(main_page, authorized_user, account_page):
    main_page.click_personal_account_button()
    account_page.wait_for_opened()

    return account_page

@pytest.fixture
def reset_password_page_opened(forgot_password_page, reset_password_page, registered_user_data):
    forgot_password_page.open()
    forgot_password_page.go_to_password_reset(registered_user_data["email"])
    reset_password_page.wait_for_opened()

    return reset_password_page
