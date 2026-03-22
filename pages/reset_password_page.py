import allure

from config.urls import RESET_PASSWORD_PAGE_URL
from pages.base_page import BasePage
from locators.reset_password_page_locators import ResetPasswordPageLocators


class ResetPasswordPage(BasePage):

    PAGE_URL = RESET_PASSWORD_PAGE_URL

    @allure.step("Нажать на кнопку показать/скрыть пароль")
    def click_show_hide_password_button(self):
        self.click_after_wait(ResetPasswordPageLocators.SHOW_HIDE_PASSWORD_BUTTON)

    def get_password_input_div_class(self):
        return self.get_attribute(
            ResetPasswordPageLocators.PASSWORD_INPUT_DIV,
            "class"
        )
