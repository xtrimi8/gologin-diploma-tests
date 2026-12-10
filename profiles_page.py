from typing import List
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from config import UI_URL


class ProfilesPage:
    BODY = (By.TAG_NAME, "body")
    ADD_PROFILE_BTN = (By.XPATH, "//button[contains(., 'Add profile')]")
    ALL_PROFILES_BTN = (By.XPATH, "//button[contains(., 'All profiles')]")
    PROFILE_ROWS = (By.CSS_SELECTOR, "div.gologin-table-row")

    # Элементы внутри строки профиля
    ROW_CHECKBOX = (By.CSS_SELECTOR, "input[type='checkbox']")
    ROW_NAME = (By.CSS_SELECTOR, ".new-name-cell span")
    ROW_THREE_DOTS = (By.CSS_SELECTOR, "[data-dnd-blocker='true']")
    ROW_ADD_NOTE = (By.XPATH, ".//div[contains(@class, 'new-notes-cell')]")
    ROW_NOTE_EDITOR = (By.CSS_SELECTOR, ".new-notes-cell .ql-editor")
    ROW_PROXY_INPUT = (
        By.CSS_SELECTOR,
        ".new-proxy-cell input[placeholder='Search for location...']",
    )
    TAG_INPUT = (By.CSS_SELECTOR, "input[placeholder='Add tag...']")

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 20)

    def wait_for_workspace_load(self) -> bool:
        self.wait.until(EC.url_to_be(f"{UI_URL}/profileList"))
        self.wait.until(
            lambda d: len(d.find_element(*self.BODY).text.strip()) > 0
        )
        self.wait.until(EC.element_to_be_clickable(self.ADD_PROFILE_BTN))
        return True

    def get_profile_rows(self) -> List[WebElement]:
        self.wait.until(EC.presence_of_element_located(self.PROFILE_ROWS))
        return self.driver.find_elements(*self.PROFILE_ROWS)

    def get_profile_names(self) -> List[str]:
        rows = self.get_profile_rows()
        names: List[str] = []
        for row in rows:
            spans = row.find_elements(*self.ROW_NAME)
            if spans and spans[0].text.strip():
                names.append(spans[0].text.strip())
        return names

    def click_add_profile(self) -> None:
        btn = self.wait.until(EC.element_to_be_clickable(self.ADD_PROFILE_BTN))
        btn.click()

    def open_folder_by_name(self, folder_name: str) -> None:
        folder_locator = (
            By.XPATH,
            f"//button[contains(., '{folder_name}')] | //div[@role='tab'][contains(., '{folder_name}')]",
        )
        folder_el = self.wait.until(EC.element_to_be_clickable(folder_locator))
        folder_el.click()

    def open_all_profiles(self) -> None:
        btn = self.wait.until(EC.element_to_be_clickable(self.ALL_PROFILES_BTN))
        btn.click()

    def edit_first_profile_name_and_note(self, new_name: str, note_text: str) -> None:
        rows = self.get_profile_rows()
        first_row = rows[0]

        name_el = first_row.find_element(*self.ROW_NAME)
        name_el.click()
        active_input = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".new-name-cell input"))
        )
        active_input.send_keys(Keys.CONTROL, "a")
        active_input.send_keys(new_name)
        active_input.send_keys(Keys.ENTER)

        note_cell = first_row.find_element(*self.ROW_ADD_NOTE)
        note_cell.click()
        editor = self.wait.until(
            EC.visibility_of_element_located(self.ROW_NOTE_EDITOR)
        )
        editor.send_keys(Keys.CONTROL, "a")
        editor.send_keys(note_text)
        self.driver.find_element(*self.BODY).click()

    def select_builtin_proxy_for_first_profile(self, country: str) -> str:
        rows = self.get_profile_rows()
        first_row = rows[0]
        proxy_input = first_row.find_element(*self.ROW_PROXY_INPUT)
        proxy_input.click()
        proxy_input.send_keys(Keys.CONTROL, "a")
        proxy_input.send_keys(country)

        option_locator = (
            By.XPATH,
            f"//*[normalize-space()='{country}' and not(ancestor::div[contains(@class, 'gologin-table-row')])]",
        )
        options = self.wait.until(
            EC.presence_of_all_elements_located(option_locator)
        )
        self.driver.execute_script("arguments[0].click();", options[-1])

        self.wait.until(
            lambda d: country.lower()
            in first_row.find_element(By.CSS_SELECTOR, ".new-proxy-cell").text.lower()
            or len(
                first_row.find_element(*self.ROW_PROXY_INPUT).get_attribute("value") or ""
            )
            > 0
        )
        cell_text = first_row.find_element(By.CSS_SELECTOR, ".new-proxy-cell").text
        input_val = first_row.find_element(*self.ROW_PROXY_INPUT).get_attribute("value") or ""
        return f"{cell_text} {input_val}".strip()

    def manage_tag_on_first_profile(self, tag_name: str) -> bool:
        rows = self.get_profile_rows()
        first_row = rows[0]
        ActionChains(self.driver).move_to_element(first_row).perform()

        checkbox = self.wait.until(
            lambda d: first_row.find_element(*self.ROW_CHECKBOX)
        )
        self.driver.execute_script("arguments[0].click();", checkbox)
        if not checkbox.is_selected():
            checkbox.find_element(By.XPATH, "..").click()

        edit_tags_locator = (By.XPATH, "//*[normalize-space()='Edit tags']")
        edit_tags_btn = self.wait.until(EC.element_to_be_clickable(edit_tags_locator))
        edit_tags_btn.click()

        tag_input = self.wait.until(
            EC.visibility_of_element_located(self.TAG_INPUT)
        )
        tag_input.click()
        tag_input.send_keys(tag_name)

        # Кликаем по заголовку внутри окна тегов, чтобы сохранить тег без закрытия окна
        popover_header = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[contains(text(), 'profile tags')]")
            )
        )
        popover_header.click()

        created_tag_locator = (
            By.XPATH,
            f"//*[contains(., '{tag_name}') and not(.//input)]",
        )
        created_tag = self.wait.until(
            EC.visibility_of_element_located(created_tag_locator)
        )
        is_created = created_tag.is_displayed()

        # Удаляем созданный тег нажатием на крестик рядом с ним в этом же окне
        delete_icon_locator = (
            By.XPATH,
            f"//*[contains(., '{tag_name}') and not(.//input)]//*[name()='svg']",
        )
        delete_icons = self.driver.find_elements(*delete_icon_locator)
        if delete_icons:
            delete_icons[-1].click()

        self.driver.find_element(*self.BODY).click()
        return is_created

    def delete_first_profile_via_checkbox(self) -> None:
        rows = self.get_profile_rows()
        first_row = rows[0]
        ActionChains(self.driver).move_to_element(first_row).perform()

        checkbox = self.wait.until(
            lambda d: first_row.find_element(*self.ROW_CHECKBOX)
        )
        self.driver.execute_script("arguments[0].click();", checkbox)
        if not checkbox.is_selected():
            checkbox.find_element(By.XPATH, "..").click()

        bulk_delete_locator = (
            By.XPATH,
            "//*[normalize-space()='Delete' or normalize-space()='Удалить']",
        )
        delete_btn = self.wait.until(EC.element_to_be_clickable(bulk_delete_locator))
        delete_btn.click()

        confirm_locator = (
            By.XPATH,
            "//*[normalize-space()='Yes' or normalize-space()='Да']",
        )
        confirm_btn = self.wait.until(EC.element_to_be_clickable(confirm_locator))
        self.driver.execute_script("arguments[0].click();", confirm_btn)

    def delete_first_profile_via_menu(self) -> None:
        rows = self.get_profile_rows()
        three_dots = rows[0].find_element(*self.ROW_THREE_DOTS)
        three_dots.click()

        menu_delete_locator = (
            By.XPATH,
            "//*[normalize-space()='Delete' or normalize-space()='Удалить']",
        )
        delete_item = self.wait.until(EC.element_to_be_clickable(menu_delete_locator))
        delete_item.click()

        confirm_locator = (
            By.XPATH,
            "//*[normalize-space()='Yes' or normalize-space()='Да']",
        )
        confirm_btn = self.wait.until(EC.element_to_be_clickable(confirm_locator))
        self.driver.execute_script("arguments[0].click();", confirm_btn)
