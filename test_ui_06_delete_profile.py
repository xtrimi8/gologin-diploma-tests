import pytest
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait

from pages.profiles_page import ProfilesPage

pytestmark = pytest.mark.ui


def test_delete_profile_via_checkbox(driver: WebDriver) -> None:
    profiles_page = ProfilesPage(driver)
    assert profiles_page.wait_for_workspace_load()

    initial_names = profiles_page.get_profile_names()
    assert len(initial_names) > 0, "Список профилей пуст"

    profiles_page.delete_first_profile_via_checkbox()

    WebDriverWait(driver, 20, ignored_exceptions=[StaleElementReferenceException]).until(
        lambda d: len(profiles_page.get_profile_names()) < len(initial_names)
    )
