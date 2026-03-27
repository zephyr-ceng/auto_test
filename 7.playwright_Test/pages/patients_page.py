import time
from typing import Any, List, Optional

from core.base_page import BasePage
from pages.login_page import LoginPage
from utils.yaml_reader import YamlManager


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
        self._accept_webgl_ack()
        if "/login" in self.driver.url:
            self._force_login_and_reload()

    def _accept_webgl_ack(self) -> None:
        ack_selector = self._selector("ack_button")
        if not ack_selector:
            return
        try:
            ack = self.driver.locator(ack_selector).first
            if ack.count() > 0 and ack.is_visible():
                ack.click()
                self.driver.wait_for_load_state("networkidle")
                self.driver.wait_for_timeout(800)
        except Exception:
            return

    def _force_login_and_reload(self) -> None:
        new_cookies = LoginPage(self.driver, self.logger).get_cookies(
            self.login_username, self.login_password
        )
        if not new_cookies:
            return
        local_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time()))
        self.cookies = new_cookies
        self.cookies_write_time = local_time
        self._config.update(self.config_path, {"cookies_write_time": local_time})
        self._config.update(self.config_path, {"cookies": self.cookies})
        self.driver.context.clear_cookies()
        self.driver.context.add_cookies(self.cookies)
        self.driver.goto(self.url)
        self.driver.wait_for_load_state("networkidle")
        self._accept_webgl_ack()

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
        if lower_text in {"male", "m", "男", "男性"}:
            male_selector = self._selector("gender_male")
            return self.click(male_selector) if male_selector else False
        if lower_text in {"female", "f", "女", "女性"}:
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

    def _count_page_items(self, tab_selector_key: str, rows_selector_key: str, number: int) -> int:
        if number <= 0:
            raise ValueError("number must be > 0")

        tab_selector = self._selector(tab_selector_key)
        rows_selector = self._selector(rows_selector_key)
        trigger = self._selector("page_size_trigger")
        options = self._selector("page_size_option")
        if not rows_selector:
            raise RuntimeError(f"missing rows locator: {rows_selector_key}")
        if not trigger or not options:
            raise RuntimeError("page size locators are not configured in data/patients_data.yaml")

        if tab_selector:
            self.click(tab_selector)
            self.driver.wait_for_timeout(600)
        if not self.click(trigger):
            raise RuntimeError("failed to open page size dropdown")
        if not self.click_by_text(options, str(number)):
            raise RuntimeError(f"failed to select page size option: {number}")
        self.driver.wait_for_timeout(800)
        return self.count_elements(rows_selector)

    def count_patients(self, number: int) -> int:
        self.open_url()
        return self._count_page_items("patient_management_tab", "patients_rows", number)

    def count_designs(self, number: int) -> int:
        self.open_url()
        return self._count_page_items("design_management_tab", "designs_rows", number)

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
        return None

    def create_patient_invalid(
            self,
            name: str,
            birthday: str = "",
            phone: str = "",
            gender: str = "",
            remark: str = "",
    ) -> Optional[str]:
        self.create_patient(name, birthday, phone, gender, remark)
        return self._first_error_text()

    def create_patient_effective(
            self,
            name: str,
            birthday: str = "",
            phone: str = "",
            gender: str = "",
            remark: str = "",
    ) -> Optional[str]:
        self.create_patient(name, birthday, phone, gender, remark)
        return self.driver.url

    def select_patient(self, name: str, phone: str) -> bool:
        """通过 name/phone/gender 查询患者，存在返回 True，不存在返回 False。"""
        self.open_url()
        # 点击病患管理后查找相关元素
        tab = self._selector("patient_management_tab")
        if tab:
            self.click(tab)
            self.driver.wait_for_timeout(500)

        name_input = self._selector("patient_search_name_input")
        phone_input = self._selector("patient_search_phone_input")
        search_button = self._selector("patient_search_button")
        row_selector = self._selector("patients_rows")
        if not name_input or not phone_input or not search_button or not row_selector:
            raise RuntimeError("patient query locators are not configured in data/patients_data.yaml")

        self.type_text(name_input, name or "", clear_first=True)
        self.type_text(phone_input, phone or "", clear_first=True)
        self.click(search_button)
        self.driver.wait_for_timeout(1200)
        rows = self.driver.locator(row_selector)
        res = []
        ele_count = rows.count()
        if ele_count > 0:
            for i in range(ele_count):
                row = rows.nth(i)
                cells = row.locator("td")
                row_name = cells.nth(0).inner_text().strip()
                row_phone = cells.nth(1).inner_text().strip()
                if name in row_name or phone in row_phone or not row_name or not row_phone:
                    res.append(True)
                else:
                    res.append(False)
            for i in range(len(res)):
                if res[i] is True:
                    return True
            return False
        else:
            return True


    def select_design(self, name: str, status: str) -> bool:
        """查询手术设计：先切到设计管理，再按姓名和状态筛选。"""
        if status == '' or status is None:
            status = "全部状态"
        valid_status = {"全部状态", "编辑中", "设计完成", "手术中", "完成手术"}
        if status not in valid_status:
            print(f"请输入指定类型参数")
            raise ValueError(f"invalid status: {status}")

        self.open_url()
        # 点击设计管理
        tab = self._selector("design_management_tab")
        if tab:
            self.click(tab)
            self.driver.wait_for_timeout(500)

        # 元素定位
        name_input = self._selector("design_search_name_input")
        status_trigger = self._selector("design_status_trigger")
        status_option = self._selector("design_status_option")
        search_button = self._selector("design_search_button")
        cards_selector = self._selector("designs_rows")
        if not name_input or not status_trigger or not status_option or not search_button or not cards_selector:
            raise RuntimeError("design query locators are not configured in data/patients_data.yaml")

        self.type_text(name_input, name or "", clear_first=True)
        self.click(status_trigger)
        self.click_by_text(status_option,status)
        self.click(search_button)
        # if not self.type_text(name_input, name or "", clear_first=True) or not self.click_by_text(status_trigger) or self.click(search_button):
        #     return False
        self.driver.wait_for_timeout(1200)
        cards = self.driver.locator(cards_selector)
        if not name:
            return cards.count() > 0
        return cards.filter(has_text=name).count() > 0


if __name__ == "__main__":
    from core.browser_manager import BrowserManager
    from utils.logger import Logger

    log = Logger("patients")
    manager = BrowserManager(browser_type="chromium", headless=False, logger=log)
    try:
        page = manager.start()
        pp = PatientsPage(page, log)
        # print(pp.select_patient('test', '16666666666'))
        # print(pp.select_design('test',''))
        print(pp.select_design('',''))
    finally:
        manager.close()
