from typing import Generator
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from config import WEB_TOKEN


@pytest.fixture(scope="function")
def driver() -> Generator[WebDriver, None, None]:
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    browser = webdriver.Chrome(options=options)

    browser.get("https://app.gologin.com")

    browser.execute_script(
        f"window.localStorage.setItem('@gologin:access_token', '{WEB_TOKEN}');"
    )

    browser.get("https://app.gologin.com/profileList")

    yield browser
    browser.quit()
