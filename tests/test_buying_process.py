import allure
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_generator import DataGenerator


@allure.feature("TechStore E2E та регресійне тестування")
class TestBuyingProcess:
    @allure.story("Авторизація користувача")
    @allure.title("Тест 1: Успішний вхід стандартного користувача")
    def test_successful_login(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        assert inventory_page.get_title() == "Products"

    @allure.story("Авторизація користувача")
    @allure.title("Тест 2: Помилка входу для заблокованого користувача")
    def test_locked_out_user_login(self, driver):
        login_page = LoginPage(driver)

        login_page.open()
        login_page.login("locked_out_user", "secret_sauce")

        assert "Sorry, this user has been locked out" in login_page.get_error_text()

    @allure.story("Авторизація користувача")
    @allure.title("Тест 3: Помилка входу з невірним паролем")
    def test_invalid_password_login(self, driver):
        login_page = LoginPage(driver)

        login_page.open()
        login_page.login("standard_user", DataGenerator.random_string(10))

        assert "Username and password do not match" in login_page.get_error_text()

    @allure.story("Каталог та сортування")
    @allure.title("Тест 4: Сортування товарів за ціною від дешевших до дорожчих")
    def test_sort_products_low_to_high(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.sort_products("lohi")

        prices = inventory_page.get_all_product_prices()
        assert prices == sorted(prices)

    @allure.story("Каталог та сортування")
    @allure.title("Тест 5: Сортування товарів за алфавітом у зворотному порядку (Z-A)")
    def test_sort_products_name_desc(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.sort_products("za")

        names = inventory_page.get_all_product_names()
        assert names == sorted(names, reverse=True)

    @allure.story("Робота з кошиком")
    @allure.title("Тест 6: Додавання кількох товарів до кошика та перевірка лічильника")
    def test_add_multiple_items_to_cart(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.add_product_to_cart("Sauce Labs Bike Light")
        assert inventory_page.get_cart_count() == 2

        inventory_page.go_to_cart()
        assert cart_page.is_product_in_cart("Sauce Labs Backpack")
        assert cart_page.is_product_in_cart("Sauce Labs Bike Light")

    @allure.story("Робота з кошиком")
    @allure.title("Тест 7: Видалення товару з кошика")
    def test_remove_item_from_cart(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        inventory_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
        inventory_page.go_to_cart()
        assert cart_page.is_product_in_cart("Sauce Labs Bolt T-Shirt")

        cart_page.remove_product("Sauce Labs Bolt T-Shirt")
        assert not cart_page.is_product_in_cart("Sauce Labs Bolt T-Shirt")

    @allure.story("Оформлення замовлення (E2E)")
    @allure.title("Тест 8: Наскрізний цикл покупки товару (E2E)")
    def test_full_buying_process_e2e(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)
        checkout_page = CheckoutPage(driver)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.go_to_cart()
        assert cart_page.is_product_in_cart("Sauce Labs Backpack")

        cart_page.click_checkout()
        checkout_page.fill_shipping_info(
            DataGenerator.random_first_name(),
            DataGenerator.random_last_name(),
            DataGenerator.random_postal_code(),
        )
        checkout_page.click_continue()
        assert checkout_page.is_total_displayed()

        checkout_page.click_finish()
        assert checkout_page.get_complete_header() == "Thank you for your order!"

    @allure.story("Оформлення замовлення (E2E)")
    @allure.title("Тест 9: Валідація порожнього поштового індексу при оформленні замовлення")
    def test_checkout_missing_postal_code(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)
        checkout_page = CheckoutPage(driver)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        inventory_page.add_product_to_cart("Sauce Labs Onesie")
        inventory_page.go_to_cart()
        cart_page.click_checkout()

        checkout_page.fill_shipping_info(
            DataGenerator.random_first_name(),
            DataGenerator.random_last_name(),
            "",
        )
        checkout_page.click_continue()
        assert "Postal Code is required" in checkout_page.get_error_message()

    @allure.story("Навігація та сесія")
    @allure.title("Тест 10: Вихід користувача із системи (Logout)")
    def test_user_logout(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.logout()

        assert login_page.get_current_url() == LoginPage.URL