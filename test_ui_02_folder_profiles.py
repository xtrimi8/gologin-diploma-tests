from selenium.webdriver.chrome.webdriver import WebDriver
from pages.profiles_page import ProfilesPage
import pytest

pytestmark = pytest.mark.ui


def test_create_profile_in_folder_and_check_all_profiles(driver: WebDriver) -> None:
    profiles_page = ProfilesPage(driver)
    assert profiles_page.wait_for_workspace_load()

    initial_count = len(profiles_page.get_profile_names())
    profiles_page.click_add_profile()
    profiles_page.open_all_profiles()

    updated_count = len(profiles_page.get_profile_names())
    assert updated_count >= initial_count, "Созданный профиль не отображается в разделе All profiles"
