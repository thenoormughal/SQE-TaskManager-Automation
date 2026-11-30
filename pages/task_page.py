from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from selenium.common.exceptions import (
    StaleElementReferenceException,
    NoSuchElementException
)

from pages.base_page import BasePage


class TaskPage(BasePage):

    TITLE_INPUT = (By.ID, "task-title")

    ADD_BUTTON = (
        By.CSS_SELECTOR,
        "#new-task-form button[type='submit']"
    )

    TASK_LIST = (By.ID, "tasks-list")

    TASK_ITEMS = (By.CSS_SELECTOR, ".task-item")

    PAGE_HEADING = (
        By.CSS_SELECTOR,
        ".navbar-brand"
    )

    def get_heading(self):
        return self.get_text(self.PAGE_HEADING)

    def get_task_titles(self):

        def read_titles(driver):
            elements = driver.find_elements(
                By.CSS_SELECTOR,
                ".task-title"
            )

            return {
                "titles": [
                    element.text for element in elements
                ]
            }

        result = self.wait.until(read_titles)

        return result["titles"]

    def task_exists(self, title):
        return title in self.get_task_titles()

    def get_task_row(self, title):

        rows = self.driver.find_elements(
            *self.TASK_ITEMS
        )

        for row in rows:

            label = row.find_element(
                By.CSS_SELECTOR,
                ".task-title"
            )

            if label.text == title:
                return row

        return None

    def click_task_action(self, title, selector):

        def perform_click(driver):

            row = self.get_task_row(title)

            if row is None:
                return False

            button = row.find_element(
                By.CSS_SELECTOR,
                selector
            )

            if button.is_displayed() and button.is_enabled():
                button.click()
                return True

            return False

        self.wait.until(perform_click)

    def add_task(self, title):

        self.type_text(
            self.TITLE_INPUT,
            title
        )

        self.click(self.ADD_BUTTON)

        self.wait.until(
            lambda driver: self.task_exists(title)
        )

        self.wait.until(
            lambda driver: self.find(
                self.TITLE_INPUT
            ).get_attribute("value") == ""
        )

    def submit_empty_task(self):

        self.find(self.TITLE_INPUT).clear()

        self.click(self.ADD_BUTTON)

    def edit_task(self, old_title, new_title):

        self.click_task_action(
            old_title,
            ".btn-outline-secondary"
        )

        alert = self.wait.until(
            EC.alert_is_present()
        )

        alert.send_keys(new_title)
        alert.accept()

        self.wait.until(
            lambda driver: (
                self.task_exists(new_title)
                and not self.task_exists(old_title)
            )
        )

    def complete_task(self, title):

        self.click_task_action(
            title,
            "input[type='checkbox']"
        )

        self.wait.until(
            lambda driver: self.is_completed(title)
        )

    def is_completed(self, title):

        def read_status(driver):

            row = self.get_task_row(title)

            if row is None:
                return False

            classes = row.get_attribute("class")

            return {
                "completed": "completed" in classes.split()
            }

        result = self.wait.until(read_status)

        return result["completed"]

    def delete_task(self, title):

        self.click_task_action(
            title,
            ".btn-outline-danger"
        )

        self.wait.until(
            lambda driver: not self.task_exists(title)
        )