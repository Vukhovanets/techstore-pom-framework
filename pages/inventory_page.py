import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class InventoryPage(BasePage):
    PAGE_TITLE = (By.CLASS_NAME, "title")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    @staticmethod
    def _add_button_locator(product_name: str) -> tuple[str, str]:
        slug = product_name.lower().replace(" ", "-")
        return (By.ID, f"add-to-cart-{slug}")

    @staticmethod
    def _remove_button_locator(product_name: str) -> tuple[str, str]:
        slug = product_name.lower().replace(" ", "-")
        return (By.ID, f"remove-{slug}")

    @allure.step("Перевірка заголовка каталогу товарів")
    def get_title(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    @allure.step("Користувач додає товар '{product_name}' до кошика")
    def add_product_to_cart(self, product_name: str) -> None:
        self.click(self._add_button_locator(product_name))

    @allure.step("Користувач видаляє товар '{product_name}' зі сторінки каталогу")
    def remove_product_from_catalog(self, product_name: str) -> None:
        self.click(self._remove_button_locator(product_name))

    @allure.step("Отримання кількості товарів на іконці кошика")
    def get_cart_count(self) -> int:
        if not self.is_visible(self.CART_BADGE):
            return 0
        return int(self.get_text(self.CART_BADGE))

    @allure.step("Користувач переходить до кошика")
    def go_to_cart(self) -> None:
        self.click(self.CART_LINK)

    @allure.step("Користувач сортує товари за критерієм '{sort_value}'")
    def sort_products(self, sort_value: str) -> None:
        dropdown = Select(self.find(self.SORT_DROPDOWN))
        dropdown.select_by_value(sort_value)

    @allure.step("Отримання списку назв усіх товарів на сторінці")
    def get_all_product_names(self) -> list[str]:
        return [el.text for el in self.find_all(self.ITEM_NAMES)]

    @allure.step("Отримання списку цін усіх товарів на сторінці")
    def get_all_product_prices(self) -> list[float]:
        return [float(el.text.replace("$", "")) for el in self.find_all(self.ITEM_PRICES)]

    @allure.step("Користувач виходить із системи через бічне меню")
    def logout(self) -> None:
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)