from selenium.webdriver.common.by import By


class FeedPageLocators:
    FIRST_ORDER_CARD = (By.XPATH, "(//a[contains(@class, 'OrderHistory_link__1iNby')])[1]")
    ORDER_DETAILS_MODAL = (By.XPATH, "//p[text()='Cостав']/ancestor::section[contains(@class, 'Modal_modal__P3_V5')]")
    ORDER_NUMBERS = (By.XPATH, "(//div[contains(@class, 'OrderHistory_textBox')])/p[1]")
    ORDERS_COMPLETED_ALL_TIME = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    ORDERS_COMPLETED_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    IN_PROGRESS_LIST = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__1YFem')]")
