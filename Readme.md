# TechStore Automated Testing Framework

Автоматизований тестовий фреймворк для перевірки критичного шляху користувача (Swag Labs) на основі патерну **Page Object Model** з використанням **Python, Selenium WebDriver, Pytest та Allure**.

## Структура проєкту

```text
final_project/
├── pages/               # Page Object класи (BasePage, LoginPage, InventoryPage, CartPage, CheckoutPage)
├── tests/               # Тестові сценарії (test_buying_process.py — 10 тестів)
├── utils/               # Допоміжні утиліти та генератор тестових даних
├── reports/             # Папка для результатів Allure (додана до .gitignore)
├── conftest.py          # Фікстури керування WebDriver та хуки скріншотів
├── pytest.ini           # Конфігурація запуску Pytest
├── requirements.txt     # Залежності проєкту
├── Dockerfile           # Конфігурація для запуску в Docker
└── Jenkinsfile          # Пайплайн для інтеграції в Jenkins CI/CD