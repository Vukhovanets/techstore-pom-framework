import allure
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    @staticmethod
    def _remove_button_locator(product_name: str) -> tuple[str, str]:
        slug = product_name.lower().replace(" ", "-")
        return (By.ID, f"remove-{slug}")

    @allure.step("Отримання переліку товарів у кошику")
    def get_cart_items(self) -> list[str]:
        for attempt in range(3):
            try:
                elements = self.wait.until(
                    EC.visibility_of_all_elements_located(self.CART_ITEM_NAMES)
                )
                return [el.text for el in elements]
            except StaleElementReferenceException:
                if attempt == 2:
                    raise
            except TimeoutException:
                return []
        return []

    @allure.step("Перевірка наявності товару '{product_name}' у кошику")
    def is_product_in_cart(self, product_name: str) -> bool:
        return product_name in self.get_cart_items()

    @allure.step("Користувач видаляє товар '{product_name}' з кошика")
    def remove_product(self, product_name: str) -> None:
        self.click(self._remove_button_locator(product_name))

    @allure.step("Користувач натискає кнопку «Checkout»")
    def click_checkout(self) -> None:
        self.click(self.CHECKOUT_BUTTON)

    @allure.step("Користувач натискає кнопку «Continue Shopping»")
    def click_continue_shopping(self) -> None:
        self.click(self.CONTINUE_SHOPPING_BUTTON)