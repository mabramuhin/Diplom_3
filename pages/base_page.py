import allure
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    PAGE_URL = None

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, timeout)

    def open(self):
        with allure.step(f"Открыть страницу: {self.__class__.__name__}"):
            if self.PAGE_URL is None:
                raise ValueError(f"PAGE_URL не задан для {self.__class__.__name__}")
            self.driver.get(self.PAGE_URL)

    def wait_for_visibility_of_element_located(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_presence_of_all_elements_located(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def wait_for_clickable(self, locator_or_element):
        return self.wait.until(EC.element_to_be_clickable(locator_or_element))

    def wait_modal_is_closed(self, locator):
        self.wait.until(lambda driver: "Modal_modal_opened__3ISw4" not in driver.find_element(*locator).get_attribute("class").split())

    def wait_for_opened(self):
        return self.wait.until(EC.url_contains(self.PAGE_URL))

    def click_after_wait(self, locator_or_element):
        self.wait_for_clickable(locator_or_element).click()

    def fill_input(self, locator, value):
        element = self.wait_for_visibility_of_element_located(locator)
        element.clear()
        element.send_keys(value)
        return element

    def get_current_url(self):
        return self.driver.current_url

    def get_attribute(self, locator, attribute_name):
        element = self.wait_for_visibility_of_element_located(locator)
        return element.get_attribute(attribute_name)

    def get_text(self, locator):
        element = self.wait_for_visibility_of_element_located(locator)
        return element.text

    def get_element_class(self, locator):
        return self.get_attribute(locator,"class")

    def check_modal_is_opened(self, locator):
        return "Modal_modal_opened__3ISw4" in self.get_element_class(locator)

    @allure.step("Авторизоваться в системе с помощью localStorage")
    def upload_token_to_session(self, access_token, refresh_token):
        self.driver.execute_script(
            "window.localStorage.setItem(arguments[0], arguments[1]);",
            "accessToken",
            access_token,
        )

        self.driver.execute_script(
            "window.localStorage.setItem(arguments[0], arguments[1]);",
            "refreshToken",
            refresh_token,
        )

    def drag_and_drop(self, source, target):
        actions = ActionChains(self.driver)
        actions.drag_and_drop(source, target).perform()
