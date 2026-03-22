from selenium.webdriver.common.by import By


class ResetPasswordPageLocators:
    SHOW_HIDE_PASSWORD_BUTTON = (By.CLASS_NAME, "input__icon-action")
    PASSWORD_INPUT_DIV = (By.XPATH, "//input[@name='Введите новый пароль']/parent::div")
