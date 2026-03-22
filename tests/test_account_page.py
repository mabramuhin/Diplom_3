import allure


@allure.feature("Личный кабинет")
class TestAccountPage:

    @allure.title("Переход по клику на «Личный кабинет»")
    def test_open_personal_account_page(self, authorized_user, main_page, account_page):
        main_page.click_personal_account_button()
        account_page.wait_for_opened()

        assert "profile" in account_page.get_current_url()

    @allure.title("Переход в раздел «История заказов»")
    def test_open_order_history_section(self, account_page_opened):
        account_page_opened.click_order_history()

        assert "order-history" in account_page_opened.get_current_url()

    @allure.title("Выход из аккаунта")
    def test_logout_from_account(self, account_page_opened, login_page):
        account_page_opened.click_logout()
        login_page.wait_for_opened()

        assert "login" in login_page.get_current_url()
