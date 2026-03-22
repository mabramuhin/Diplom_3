import allure
from config.urls import MAIN_PAGE_URL, FEED_PAGE_URL


@allure.feature("Основной функционал")
class TestMainPage:

    @allure.title("Переход по клику на «Конструктор»")
    def test_open_constructor(self, main_page):
        main_page.click_personal_account_button()
        main_page.click_constructor_button()

        assert main_page.get_current_url() == MAIN_PAGE_URL

    @allure.title("Переход по клику на «Лента заказов»")
    def test_open_order_feed(self, main_page):
        main_page.click_order_feed_button()

        assert main_page.get_current_url() == FEED_PAGE_URL

    @allure.title("Если кликнуть на ингредиент, появится всплывающее окно с деталями")
    def test_click_ingredient_opens_details_modal(self, main_page):
        main_page.click_ingredient()

        assert main_page.check_ingredient_modal_is_opened()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_ingredient_modal_by_close_button(self, main_page):
        main_page.click_ingredient()
        main_page.close_modal()

        assert not main_page.check_ingredient_modal_is_opened()

    @allure.title("При добавлении ингредиента в заказ увеличивается каунтер данного ингредиента")
    def test_increase_bun_counter_after_adding_bun(self, main_page):
        initial_count = main_page.get_bun_counter()
        main_page.add_bun_to_basket()
        updated_count = main_page.get_bun_counter()

        assert updated_count == initial_count + 2

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_place_order_with_authorized_user(self, authorized_user, main_page):
        main_page.place_order()

        assert main_page.check_order_modal_is_opened()
