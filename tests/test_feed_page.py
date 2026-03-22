import allure


@allure.feature("Лента заказов")
class TestFeedPage:

    @allure.title("Если кликнуть на заказ, откроется всплывающее окно с деталями")
    def test_click_order_opens_order_details_modal(self, feed_page):
        feed_page.open()
        feed_page.click_first_order()

        assert feed_page.check_order_details_modal_is_opened

    @allure.title("Заказы пользователя из раздела «История заказов» отображаются на странице «Лента заказов»")
    def test_user_orders_from_history_are_displayed_in_feed(self, authorized_user, main_page, account_page, feed_page):
        main_page.place_order()
        main_page.close_modal()
        main_page.click_personal_account_button()

        account_page.click_order_history()
        account_last_order_number = account_page.get_last_order_number()

        feed_page.open()
        feed_order_numbers = feed_page.get_order_numbers()

        assert account_last_order_number in feed_order_numbers

    @allure.title("При создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_completed_all_time_counter_increases_after_order_creation(self, authorized_user, feed_page, main_page):
        orders_done_total_before = feed_page.get_orders_completed_all_time()
        main_page.place_order()
        orders_done_total_after = feed_page.get_orders_completed_all_time()

        assert orders_done_total_after > orders_done_total_before

    @allure.title("При создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_completed_today_counter_increases_after_order_creation(self, authorized_user, feed_page, main_page):
        orders_done_today_before = feed_page.get_orders_completed_today()
        main_page.place_order()
        orders_done_today_after = feed_page.get_orders_completed_today()

        assert orders_done_today_after > orders_done_today_before

    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_created_order_number_appears_in_progress_section(self, authorized_user, main_page, feed_page):
        main_page.place_order()
        main_page.wait_loading_order_modal()
        new_order_number = main_page.get_order_number()

        assert feed_page.check_new_order_in_progress(new_order_number)
