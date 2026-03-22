import allure
from config.urls import LOGIN_PAGE_URL
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):

    PAGE_URL = LOGIN_PAGE_URL

    @allure.step("Нажать кнопку 'Восстановить пароль'")
    def click_forgot_password_button(self):
        self.click_after_wait(LoginPageLocators.FORGOT_PASSWORD_BUTTON)
