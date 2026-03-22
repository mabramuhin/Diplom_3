from selenium.webdriver.common.by import By


class AccountPageLocators:
    ORDER_HISTORY_SECTION = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    LAST_ORDER_NUMBER = (By.XPATH, "(//div[contains(@class, 'OrderHistory_textBox')])[last()]/p[1]")
