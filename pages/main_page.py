import allure

from config.urls import BASE_URL
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):

    PAGE_URL = BASE_URL

    @allure.step("Нажать кнопку 'Личный кабинет'")
    def click_personal_account_button(self):
        self.click_after_wait(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step("Нажать кнопку 'Конструктор'")
    def click_constructor_button(self):
        self.click_after_wait(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Нажать кнопку 'Лента заказов'")
    def click_order_feed_button(self):
        self.click_after_wait(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Нажать на ингридиент")
    def click_ingredient(self):
        self.click_after_wait(MainPageLocators.INGREDIENT_BUN)

    @allure.step("Проверить, что модальное окно с описанием ингридиента закрыто")
    def check_ingredient_modal_is_opened(self):
        return self.check_modal_is_opened(MainPageLocators.INGREDIENT_DETAILS_MODAL)

    @allure.step("Проверить, что модальное окно оформленного заказа закрыто")
    def check_order_modal_is_opened(self):
        return self.check_modal_is_opened(MainPageLocators.ORDER_MODAL)

    def close_modal(self):
        self.click_after_wait(MainPageLocators.OPENED_MODAL_CLOSE_BUTTON)

    @allure.step("Добавить булочку в заказ")
    def add_bun_to_basket(self):
        source = self.wait_for_visibility_of_element_located(MainPageLocators.INGREDIENT_BUN)
        target = self.wait_for_visibility_of_element_located(MainPageLocators.CONSTRUCTOR_BASKET)
        self.drag_and_drop(source, target)

    def get_bun_counter(self):
        return int(self.get_text(MainPageLocators.INGREDIENT_BUN_COUNTER))

    @allure.step("Нажать кнопку 'Оформить заказ'")
    def click_place_order_button(self):
        self.click_after_wait(MainPageLocators.PLACE_ORDER_BUTTON)

    def get_order_number(self):
        return self.get_text(MainPageLocators.ORDER_NUMBER)

    def wait_loading_order_modal(self):
        self.wait_modal_is_closed(MainPageLocators.LOADING)

    def place_order(self):
        self.open()
        self.add_bun_to_basket()
        self.click_place_order_button()
        self.wait_loading_order_modal()
