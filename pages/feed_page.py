import allure
from selenium.common import TimeoutException

from pages.base_page import BasePage
from config.urls import FEED_PAGE_URL
from locators.feed_page_locators import FeedPageLocators


class FeedPage(BasePage):

    PAGE_URL = FEED_PAGE_URL

    @allure.step("Выбрать первый заказ из Ленты")
    def click_first_order(self):
        self.click_after_wait(FeedPageLocators.FIRST_ORDER_CARD)

    @allure.step("Проверить, что модальное окно с деталями заказа закрыто")
    def check_order_details_modal_is_opened(self):
        return self.check_modal_is_opened(FeedPageLocators.ORDER_DETAILS_MODAL)

    @allure.step("Получить список номеров заказов из Ленты")
    def get_order_numbers(self):
        orders = self.wait_for_presence_of_all_elements_located(FeedPageLocators.ORDER_NUMBERS)
        order_numbers = []
        for order in orders:
            order_numbers.append(order.text)

        return order_numbers

    @allure.step("Получить значение счётчика 'Выполнено за всё время'")
    def get_orders_completed_all_time(self):
        self.open()
        return int(self.get_text(FeedPageLocators.ORDERS_COMPLETED_ALL_TIME))

    @allure.step("Получить значение счётчика 'Выполнено за сегодня'")
    def get_orders_completed_today(self):
        self.open()
        return int(self.get_text(FeedPageLocators.ORDERS_COMPLETED_TODAY))

    @allure.step("Проверить, что заказ отображается в разделе 'В работе'")
    def check_new_order_in_progress(self, order_number):
        self.open()
        try:
            self.wait.until(lambda d: order_number in self.get_text(FeedPageLocators.IN_PROGRESS_LIST))
            return True
        except TimeoutException:
            return False
