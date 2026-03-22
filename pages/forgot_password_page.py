import allure

from config.urls import FORGOT_PASSWORD_PAGE_URL
from pages.base_page import BasePage
from locators.forgot_password_page_locators import ForgotPasswordPageLocators


class ForgotPasswordPage(BasePage):

    PAGE_URL = FORGOT_PASSWORD_PAGE_URL

    @allure.step("Заполнить поле 'Email'")
    def fill_email(self, email):
        self.fill_input(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    @allure.step("Нажать кнопку 'Восстановить'")
    def click_reset_button(self):
        self.click_after_wait(ForgotPasswordPageLocators.RESET_BUTTON)

    def go_to_password_reset(self, email):
        self.fill_email(email)
        self.click_reset_button()
