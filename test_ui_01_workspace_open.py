from selenium.webdriver.chrome.webdriver import WebDriver
from pages.profiles_page import ProfilesPage
import pytest

pytestmark = pytest.mark.ui


def test_workspace_opens_with_token(driver: WebDriver) -> None:
    profiles_page = ProfilesPage(driver)
    assert profiles_page.wait_for_workspace_load(), "Кабинет не загрузился"
    assert driver.current_url == "https://app.gologin.com/profileList"
