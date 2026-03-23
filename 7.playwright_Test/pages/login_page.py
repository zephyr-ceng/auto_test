import os
from typing import Optional, Any, List

try:
    from core.base_page import BasePage
    from utils.yaml_reader import YamlManager
except ModuleNotFoundError:
    import sys

    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
    from core.base_page import BasePage
    from utils.yaml_reader import YamlManager


class LoginPage(BasePage):
    """TARS 登录页的 Playwright 页面封装."""

    def __init__(
        self,
        driver: Any,
        logger: Optional[Any] = None,
        login_url: Optional[str] = None,
        locators_path: str = "data/login_data.yaml",
    ):
        super().__init__(driver, logger=logger)
        self.locators_path = self._resolve_locators_path(locators_path)
        cfg = self._load_config()
        self.login_url = login_url or cfg.get("url")
        self.locators = cfg.get("locators", {})
        if not isinstance(self.locators, dict) or not self.locators:
            raise RuntimeError(f"Failed to read locators from {self.locators_path}")
        self.username_input = self.locators.get("username_input")
        self.password_input = self.locators.get("password_input")
        self.login_button = self.locators.get("login_button")
        self.form_error = self.locators.get("form_error")
        self.toast_message = self.locators.get("toast_message")
        self.modal_content = self.locators.get("modal_content")
        self.ack_button = self.locators.get("ack_button")

    @staticmethod
    def _resolve_locators_path(locators_path: str) -> str:
        if os.path.isabs(locators_path) or os.path.exists(locators_path):
            return locators_path
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        fallback = os.path.join(project_root, locators_path)
        return fallback

    def _load_config(self) -> dict:
        ym = YamlManager(self.logger)
        data = ym.read(self.locators_path)
        if not data or not isinstance(data, dict):
            raise RuntimeError(f"Failed to read config from {self.locators_path}")
        return data

    def open_login_page(self) -> None:
        """ 打开登录页 """
        if not self.login_url:
            raise RuntimeError("login_url is not configured for LoginPage")
        self.driver.goto(self.login_url)
        self.driver.wait_for_load_state("networkidle") # 网络请求判定，无500ms的延迟判定

    def accept_webgl_ack(self) -> None:
        """ 处理webgl的确认弹窗 """
        if not self.ack_button:
            return
        ack_locator = self.driver.locator(self.ack_button)
        if ack_locator.count():
            ack_locator.first.click()
            self.driver.wait_for_timeout(500)

    def input_account(self, account: str) -> bool:
        """ 输入账号 """
        if not self.username_input:
            return False
        return self.type_text(self.username_input, account, clear_first=True)

    def input_password(self, password: str) -> bool:
        """ 输入密码 """
        if not self.password_input:
            return False
        return self.type_text(self.password_input, password, clear_first=True)

    def click_login(self) -> bool:
        """ 点击登录 """
        if not self.login_button:
            return False
        return self.click(self.login_button)

    def _collect_texts(self, selector: Optional[str]) -> List[str]:
        """ 获取指定元素的文本内容 """
        if not selector:
            return []
        locator = self.driver.locator(selector)
        # 方式1：使用 all_inner_texts() 批量获取
        try:
            texts = locator.all_inner_texts()
            return [text.strip() for text in texts if text and text.strip()]
        except Exception as e:
            print(f"Failed to collect texts: {e}")
            return []
        # total = locator.count() # 统计所有selector的元素
        # texts: List[str] = []
        # for index in range(total):
        #     try:
        #         text = locator.nth(index).inner_text().strip()
        #     except Exception:
        #         text = ""
        #     if text:
        #         texts.append(text) # 写入非空的文本
        # return texts

    def login_account(self, account: str, password: str) -> Optional[str]:
        """ 登录 """
        self.open_login_page()
        self.accept_webgl_ack()
        self.input_account(account)
        self.input_password(password)
        self.click_login()
        self.driver.wait_for_timeout(1200)

        texts = []
        texts.extend(self._collect_texts(self.form_error))
        texts.extend(self._collect_texts(self.toast_message))
        texts.extend(self._collect_texts(self.modal_content))

        combined = "\n".join(texts).strip() # 以换行符对文本做拼接
        print(f"combined: {combined}\n")
        return combined or None

if __name__ == "__main__":
    from utils.logger import Logger
    from core.browser_manager import BrowserManager

    log = Logger("login_test")
    manager = BrowserManager(browser_type="chromium", headless=False, logger=log)
    try:
        page = manager.start()
        login = LoginPage(page, logger=log)
        login.login_account("demo", "123456")
        login.login_account('','123')
        login.login_account('123','')
        login.login_account('','')
    finally:
        manager.close()
