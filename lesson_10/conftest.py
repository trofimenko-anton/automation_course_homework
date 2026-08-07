import pytest
from selenium import webdriver


@pytest.fixture
def chrome_browser():
    """Фикстура для запуска Chrome."""
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


@pytest.fixture
def firefox_browser():
    """Фикстура для запуска Firefox."""
    driver = webdriver.Firefox()
    yield driver
    driver.quit()
