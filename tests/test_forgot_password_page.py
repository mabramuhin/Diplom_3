import allure


@allure.feature("Восстановление пароля")
class TestForgotPasswordPage:

    @allure.title("Переход на страницу восстановления пароля по кнопке «Восстановить пароль»")
    def test_open_forgot_password_page(self, login_page, forgot_password_page):
        login_page.open()
        login_page.click_forgot_password_button()
        forgot_password_page.wait_for_opened()

        assert "forgot-password" in forgot_password_page.get_current_url()

    @allure.title("Ввод почты и клик по кнопке «Восстановить»")
    def test_enter_email_and_click_restore(self, forgot_password_page, reset_password_page, registered_user_data):
        forgot_password_page.open()
        forgot_password_page.go_to_password_reset(registered_user_data["email"])
        reset_password_page.wait_for_opened()

        assert "reset-password" in reset_password_page.get_current_url()

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его")
    def test_show_hide_password_button_makes_password_field_active(self, reset_password_page_opened):
        reset_password_page_opened.click_show_hide_password_button()
        password_div_class = reset_password_page_opened.get_password_input_div_class()

        assert "input_status_active" in password_div_class
