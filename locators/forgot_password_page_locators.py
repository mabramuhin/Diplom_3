from selenium.webdriver.common.by import By


class ForgotPasswordPageLocators:
    EMAIL_INPUT = (By.NAME, "name")
    RESET_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    