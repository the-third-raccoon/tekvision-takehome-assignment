import pytest
from utils.setup_webdriver import create_webdriver

@pytest.fixture
def webdriver():
    webdriver = create_webdriver()
    yield webdriver
    webdriver.quit()