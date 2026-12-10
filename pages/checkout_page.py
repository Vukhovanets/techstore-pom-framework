import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    SUMMARY_TOTAL = (By.CLASS_NAME, "summary_total_label")

    @allure.step("Користувач заповнює форму доставки: {first_name} {last_name}, індекс {postal_code}")
    def fill_shipping_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        if first_name:
            self.type_text(self.FIRST_NAME_INPUT, first_name)
        if last_name:
            self.type_text(self.LAST_NAME_INPUT, last_name)
        if postal_code:
            self.type_text(self.POSTAL_CODE_INPUT, postal_code)

    @allure.step("Користувач натискає кнопку «Continue» для переходу до підтвердження")
    def click_continue(self) -> None:
        self.click(self.CONTINUE_BUTTON)

    @allure.step("Користувач натискає кнопку «Finish» для завершення замовлення")
    def click_finish(self) -> None:
        self.click(self.FINISH_BUTTON)

    @allure.step("Отримання фінального повідомлення після оформлення замовлення")
    def get_complete_header(self) -> str:
        return self.get_text(self.COMPLETE_HEADER)

    @allure.step("Отримання повідомлення про помилку валідації форми доставки")
    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    @allure.step("Перевірка відображення підсумкової суми замовлення")
    def is_total_displayed(self) -> bool:
        return self.is_visible(self.SUMMARY_TOTAL)