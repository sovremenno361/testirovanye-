import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

SITE_URL = "https://www.saucedemo.com/"


class Locators:
    """Локаторы веб-элементов стенда Swag Labs."""

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_HEADER = (By.CSS_SELECTOR, "h3[data-test='error']")
    ERROR_CLOSE_BTN = (By.CLASS_NAME, "error-button")
    PAGE_TITLE = (By.CLASS_NAME, "title")
    SORT_SELECT = (By.CLASS_NAME, "product_sort_container")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    ADD_BIKE_LIGHT = (By.ID, "add-to-cart-sauce-labs-bike-light")
    REMOVE_BIKE_LIGHT = (By.ID, "remove-sauce-labs-bike-light")


@pytest.fixture
def browser():
    """Инициализация Google Chrome через webdriver-manager перед каждым тестом."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()


def submit_login_form(browser, username: str, password: str) -> None:
    """Открытие страницы входа и отправка учетных данных."""
    browser.get(SITE_URL)
    if username:
        browser.find_element(*Locators.USERNAME_INPUT).send_keys(username)
    if password:
        browser.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
    browser.find_element(*Locators.LOGIN_BUTTON).click()


def test_successful_login(browser):
    """Успешная авторизация стандартного пользователя и переход в каталог."""
    submit_login_form(browser, "standard_user", "secret_sauce")
    title = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located(Locators.PAGE_TITLE)
    )
    assert title.text == "Products"


def test_locked_out_user(browser):
    """Негативный сценарий: вход заблокированного пользователя locked_out_user."""
    submit_login_form(browser, "locked_out_user", "secret_sauce")
    error = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located(Locators.ERROR_HEADER)
    )
    assert "Epic sadface: Sorry, this user has been locked out." in error.text


def test_invalid_password(browser):
    """Негативный сценарий: корректный логин и неверный пароль."""
    submit_login_form(browser, "standard_user", "WrongPassword")
    error = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located(Locators.ERROR_HEADER)
    )
    assert (
        "Epic sadface: Username and password do not match any user in this service"
        in error.text
    )


@pytest.mark.parametrize(
    "username,password,expected_msg",
    [
        ("", "", "Epic sadface: Username is required"),
        ("standard_user", "", "Epic sadface: Password is required"),
    ],
)
def test_required_fields_validation(browser, username, password, expected_msg):
    """Проверка обязательности заполнения логина и пароля."""
    submit_login_form(browser, username, password)
    error = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located(Locators.ERROR_HEADER)
    )
    assert expected_msg in error.text


def test_catalog_sort_z_to_a(browser):
    """Проверка сортировки товаров по названию в обратном порядке (Z to A)."""
    submit_login_form(browser, "standard_user", "secret_sauce")
    WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located(Locators.SORT_SELECT)
    )
    Select(browser.find_element(*Locators.SORT_SELECT)).select_by_value("za")
    names = [el.text for el in browser.find_elements(*Locators.ITEM_NAME)]
    assert names == sorted(names, reverse=True)


def test_cart_add_and_remove_bike_light(browser):
    """Проверка добавления и удаления товара Sauce Labs Bike Light."""
    submit_login_form(browser, "standard_user", "secret_sauce")
    WebDriverWait(browser, 5).until(
        EC.element_to_be_clickable(Locators.ADD_BIKE_LIGHT)
    ).click()

    badge = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located(Locators.CART_BADGE)
    )
    assert badge.text == "1"

    browser.find_element(*Locators.REMOVE_BIKE_LIGHT).click()
    assert len(browser.find_elements(*Locators.CART_BADGE)) == 0
