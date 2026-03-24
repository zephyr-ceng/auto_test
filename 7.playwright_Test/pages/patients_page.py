import time
from typing import Any, List, Optional

from core.base_page import BasePage
from pages.login_page import LoginPage
from utils.yaml_reader import YamlManager
from utils.csv_manager import CSVManager
from utils.random_manager import RandomManager


class PatientsPage(BasePage):
    def __init__(
        self,
        driver: Any,
        logger: Optional[Any] = None,
        locators_path: str = "data/patients_data.yaml",
        config_path: str = "config/config.yaml",
    ):
        super().__init__(driver, logger)
        self.patients_dir = locators_path
        self.config_path = config_path
        self._config = YamlManager(self.logger)
        page_cfg = self._config.read(locators_path)
        if page_cfg is None:
            raise RuntimeError(f"failed to read yaml config: {locators_path}")
        shared_cfg = self._config.read(config_path)
        if shared_cfg is None:
            raise RuntimeError(f"failed to read yaml config: {config_path}")

        self.url = page_cfg.get("url")
        self.locators = page_cfg.get("locators")
        self.login_username = shared_cfg.get("username")
        self.login_password = shared_cfg.get("password")
        self.cookies = shared_cfg.get("cookies")
        self.cookies_write_time = shared_cfg.get("cookies_write_time")
        if not self.login_username or not self.login_password:
            raise RuntimeError(f"username/password not configured in {config_path}")

    def _refresh_cookies(self) -> None:
        now = time.time()
        if self.cookies_write_time is None:
            cookies_write_ts = 0.0
        else:
            time_array = time.strptime(self.cookies_write_time, "%Y-%m-%d %H:%M:%S")
            cookies_write_ts = time.mktime(time_array)

        is_expired = (
            self.cookies is None
            or self.cookies_write_time is None
            or (now - cookies_write_ts) > 24 * 3600
        )
        if not is_expired:
            return

        new_cookies = LoginPage(self.driver, self.logger).get_cookies(
            self.login_username, self.login_password
        )
        if new_cookies is None:
            return

        local_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time()))
        self.cookies = new_cookies
        self.cookies_write_time = local_time
        self._config.update(self.config_path, {"cookies_write_time": local_time})
        self._config.update(self.config_path, {"cookies": self.cookies})

    def _selector(self, key: str) -> Optional[str]:
        return self.locators.get(key)

    def _collect_texts(self, selector: Optional[str]) -> List[str]:
        if not selector:
            return []
        try:
            texts = self.driver.locator(selector).all_inner_texts()
            return [text.strip() for text in texts if text and text.strip()]
        except Exception:
            return []

    def _first_error_text(self) -> Optional[str]:
        errors: List[str] = []
        for selector in self.locators.get("error_locators", []) or []:
            errors.extend(self._collect_texts(selector))

        for key in ("name_error", "phone_error", "remark_error", "form_error", "toast_error", "modal_error"):
            errors.extend(self._collect_texts(self._selector(key)))

        return errors[0] if errors else None

    def open_url(self) -> None:
        if not self.url:
            raise RuntimeError("patients url is not configured")
        self._refresh_cookies()
        if self.cookies:
            self.driver.context.add_cookies(self.cookies)
        self.driver.goto(self.url)
        self.driver.wait_for_load_state("networkidle")

    def open_create_form(self) -> bool:
        selector = self._selector("new_patient_button")
        if not selector:
            return False
        ok = self.click(selector)
        if ok:
            self.driver.wait_for_timeout(500)
        return ok

    def input_name(self, name: str) -> bool:
        selector = self._selector("name")
        if not selector:
            return False
        return self.type_text(selector, name or "", clear_first=True)

    def input_birthday(self, birthday: str) -> bool:
        selector = self._selector("birthday")
        if not selector:
            return True
        return self.type_text(selector, birthday or "", clear_first=True)

    def input_phone(self, phone: str) -> bool:
        selector = self._selector("phone")
        if not selector:
            return True
        return self.type_text(selector, phone or "", clear_first=True)

    def select_gender(self, gender: str) -> bool:
        gender_text = (gender or "").strip()
        if not gender_text:
            return True

        generic_selector = self._selector("gender")
        if generic_selector:
            return self.type_text(generic_selector, gender_text, clear_first=True)

        lower_text = gender_text.lower()
        if lower_text in {"男", "male", "m"}:
            male_selector = self._selector("gender_male")
            return self.click(male_selector) if male_selector else False
        if lower_text in {"女", "female", "f"}:
            female_selector = self._selector("gender_female")
            return self.click(female_selector) if female_selector else False
        return False

    def input_remark(self, remark: str) -> bool:
        selector = self._selector("remark")
        if not selector:
            return True
        return self.type_text(selector, remark or "", clear_first=True)

    def click_submit(self) -> bool:
        selector = self._selector("submit")
        if not selector:
            return False
        return self.click(selector)

    def create_patient(
        self,
        name: str,
        birthday: str = "",
        phone: str = "",
        gender: str = "",
        remark: str = "",
    ) -> Optional[str]:
        self.open_url()
        self.open_create_form()
        self.input_name(name)
        self.input_birthday(birthday)
        self.input_phone(phone)
        self.select_gender(gender)
        self.input_remark(remark)
        self.click_submit()
        self.driver.wait_for_timeout(1000)
        return self._first_error_text()

    def create_patient_success_and_get_url(
        self,
        name: str,
        birthday: str = "",
        phone: str = "",
        gender: str = "",
        remark: str = "",
    ) -> str:
        self.open_url()
        self.open_create_form()
        self.input_name(name)
        self.input_birthday(birthday)
        self.input_phone(phone)
        self.select_gender(gender)
        self.input_remark(remark)
        self.click_submit()
        self.driver.wait_for_timeout(1000)
        return self.driver.url

if __name__ == "__main__":
    from core.browser_manager import BrowserManager
    from utils.logger import Logger

    log = Logger("patients")
    manager = BrowserManager(browser_type="chromium", headless=False, logger=log)
    try:
        page = manager.start()
        pp = PatientsPage(page, log)
        print(pp.create_patient("demo", "1970-01-01"))
    finally:
        manager.close()
