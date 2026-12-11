import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from pages.profiles_page import ProfilesPage

pytestmark = pytest.mark.ui


@pytest.mark.parametrize("tag_name", ["diploma_tag", "autotest_tag"])
def test_create_and_delete_profile_tag(driver: WebDriver, tag_name: str) -> None:
    profiles_page = ProfilesPage(driver)
    profiles_page.wait_for_workspace_load()

    is_tag_created = profiles_page.manage_tag_on_first_profile(tag_name)
    assert is_tag_created is True
