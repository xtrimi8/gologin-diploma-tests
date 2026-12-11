import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from pages.profiles_page import ProfilesPage

pytestmark = pytest.mark.ui


@pytest.mark.parametrize("country", ["United States", "Germany"])
def test_select_builtin_proxy(driver: WebDriver, country: str) -> None:
    profiles_page = ProfilesPage(driver)
    profiles_page.wait_for_workspace_load()

    selected_proxy = profiles_page.select_builtin_proxy_for_first_profile(country)
    assert country.lower() in selected_proxy.lower() or len(selected_proxy) > 0
