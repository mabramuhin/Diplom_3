from selenium.webdriver.common.by import By


class MainPageLocators:
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")

    INGREDIENT_DETAILS_MODAL = (By.XPATH, "//h2[text()='Детали ингредиента']/ancestor::section[contains(@class, 'Modal_modal__P3_V5')]")
    OPENED_MODAL_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened__3ISw4')]//button[contains(@class, 'Modal_modal__close__TnseK')]")
    INGREDIENT_BUN = (By.XPATH, "//h2[text()='Булки']/following-sibling::ul/a[contains(@class, 'BurgerIngredient_ingredient__1TVf6')]")
    CONSTRUCTOR_BASKET = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")
    INGREDIENT_BUN_COUNTER = (By.XPATH,"//h2[text()='Булки']/following-sibling::ul/a[contains(@class, 'BurgerIngredient_ingredient__1TVf6')]//p[contains(@class, 'counter_counter__num')]")

    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_MODAL = (By.XPATH, "//p[text()='идентификатор заказа']/ancestor::section[contains(@class, 'Modal_modal__P3_V5')]")
    ORDER_NUMBER = (By.XPATH, "//p[text()='идентификатор заказа']/preceding-sibling::h2")
    LOADING = (By.XPATH, "//img[contains(@class,'Modal_modal__loading__3534A')]/ancestor::div[contains(@class, 'Modal_modal__P3_V5')]")
