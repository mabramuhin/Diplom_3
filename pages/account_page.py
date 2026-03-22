import allure

from config.urls import ACCOUNT_PROFILE_PAGE_URL
from pages.base_page import BasePage
from locators.account_page_locators import AccountPageLocators


class AccountPage(BasePage):

    PAGE_URL = ACCOUNT_PROFILE_PAGE_URL

    @allure.step("Выбрать раздел 'История заказов'")
    def click_order_history(self):
        self.click_after_wait(AccountPageLocators.ORDER_HISTORY_SECTION)

    @allure.step("Нажать кнопку 'Выход'")
    def click_logout(self):
        self.click_after_wait(AccountPageLocators.LOGOUT_BUTTON)

    @allure.step("Получить номер последнего заказа пользователя")
    def get_last_order_number(self):
        return self.get_text(AccountPageLocators.LAST_ORDER_NUMBER)
