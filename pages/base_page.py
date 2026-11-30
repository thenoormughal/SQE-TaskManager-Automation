from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.common.exceptions import (
    StaleElementReferenceException,
    NoSuchElementException
)


class BasePage:

    def __init__(self, driver):
        self.driver = driver

        self.wait = WebDriverWait(
            driver,
            20,
            poll_frequency=0.2,
            ignored_exceptions=(
                StaleElementReferenceException,
                NoSuchElementException
            )
        )

    def open(self, url):
        self.driver.get(url)

    def find(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):

        def click_element(driver):
            element = driver.find_element(*locator)

            if element.is_displayed() and element.is_enabled():
                element.click()
                return True

            return False

        self.wait.until(click_element)

    def type_text(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.wait.until(
            lambda driver: driver.find_element(*locator).text
        )

    def refresh(self):
        self.driver.refresh()