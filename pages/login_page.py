import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Користувач відкриває сторінку авторизації")
    def open(self) -> None:
        self.open_url(self.URL)

    @allure.step("Користувач вводить логін: '{username}'")
    def enter_username(self, username: str) -> None:
        self.type_text(self.USERNAME_INPUT, username)

    @allure.step("Користувач вводить пароль")
    def enter_password(self, password: str) -> None:
        self.type_text(self.PASSWORD_INPUT, password)

    @allure.step("Користувач натискає кнопку «Увійти»")
    def click_login(self) -> None:
        self.click(self.LOGIN_BUTTON)

    @allure.step("Користувач виконує вхід під обліковим записом '{username}'")
    def login(self, username: str, password: str) -> None:
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    @allure.step("Отримання тексту помилки авторизації")
    def get_error_text(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)