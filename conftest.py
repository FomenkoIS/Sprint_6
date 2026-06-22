import pytest

from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from pages.main_page import MainPage
from pages.order_page import OrderPage

@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")  

    driver = webdriver.Firefox(options=options)

    yield driver

    driver.quit()


@pytest.fixture
def main_page(driver):

    return MainPage(driver)


@pytest.fixture
def order_page(driver):
    
    return OrderPage(driver)

