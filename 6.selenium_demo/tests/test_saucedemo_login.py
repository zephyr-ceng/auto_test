from pathlib import Path
import sys

import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from pages.saucedemo_login_page import SauceDemoLoginPage
from utils.tool.driver_manager import LocalDriverManager


@pytest.fixture
def driver():
    manager = LocalDriverManager()
    manager.connect()
    yield manager.get_driver()
    manager.close()


@pytest.mark.parametrize(
    "username,password",
    [
        ("standard_user", "secret_sauce"),
    ],
)
def test_login_success_redirects_to_inventory(driver, username, password):
    expected_url = "https://www.saucedemo.com/inventory.html"
    login_page = SauceDemoLoginPage(driver)

    login_page.open()
    login_page.login(username, password)

    WebDriverWait(driver, 10).until(EC.url_to_be(expected_url))
    assert login_page.get_current_url() == expected_url
