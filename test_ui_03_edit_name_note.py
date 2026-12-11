import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from pages.profiles_page import ProfilesPage

pytestmark = pytest.mark.ui


@pytest.mark.parametrize(
    "new_name, note_text",
    [
        ("test_test", "Тестовый профиль"),
    ],
)
def test_edit_profile_name_and_note(
    driver: WebDriver, new_name: str, note_text: str
) -> None:
    profiles_page = ProfilesPage(driver)
    assert profiles_page.wait_for_workspace_load()

    profiles_page.edit_first_profile_name_and_note(new_name, note_text)
    assert new_name in profiles_page.get_profile_names(), "Имя профиля не обновилось"
