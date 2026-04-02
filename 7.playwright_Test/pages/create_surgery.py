import time
import re
from pathlib import Path
from typing import Any, List, Optional

from core.base_page import BasePage
from utils.yaml_reader import YamlManager

class SurgeryDesign(BasePage):

    def __init__(self,driver,logger):
        super().__init__(driver,logger)
        self.logger = logger
        self.driver = driver
        self._config = YamlManager(logger).read('data/design_page.yaml')
        self.url = self._config.get('url')
        self.cookies = YamlManager(logger).read('config/config.yaml').get('cookies')


    @staticmethod
    def _is_ai_status(self, resp: Any, target_status: int = 1) -> tuple[bool, Optional[int]]:
        """Check gateway response and extract aiTaskStatus."""
        try:
            req = resp.request
            if not req:
                return False, None
            if (req.method or "").upper() != "POST":
                return False, None
            if "/tars/v1/gateway" not in (resp.url or ""):
                return False, None

            req_headers = {}
            try:
                req_headers = req.headers or {}
            except Exception:
                req_headers = {}
            origin = (req_headers.get("origin") or req_headers.get("Origin") or "").strip()
            if origin and origin != "https://x.finetool.cn":
                return False, None

            statuses: List[int] = []

            def _collect_statuses(payload: Any) -> None:
                if isinstance(payload, dict):
                    if "aiTaskStatus" in payload:
                        try:
                            statuses.append(int(payload["aiTaskStatus"]))
                        except Exception:
                            pass
                    for value in payload.values():
                        _collect_statuses(value)
                elif isinstance(payload, list):
                    for value in payload:
                        _collect_statuses(value)

            try:
                body = resp.json()
                _collect_statuses(body)
            except Exception:
                body_text = ""
                try:
                    body_text = resp.text() or ""
                except Exception:
                    body_text = ""
                if body_text:
                    matches = re.findall(r'"aiTaskStatus"\s*:\s*(\d+)', body_text)
                    for m in matches:
                        try:
                            statuses.append(int(m))
                        except Exception:
                            pass

            if not statuses:
                return False, None

            current = target_status if target_status in statuses else statuses[0]
            return current == target_status, current
        except Exception:
            return False, None

    def upload_file(self):
        self.driver.goto(self.url)
        self.driver.context.add_cookies(self.cookies)
        self.driver.wait_for_load_state("networkidle")
        self.driver.wait_for_timeout(800)
        self.take_screenshot('访问测试')
        self.driver.locator()
        # TODO:添加点击'导入数据'，然后传入所有文件等待解析,然后判定元素文本内容‘导入中-100%’，这个100%会从1%变化到100%

        return self.driver.url


if __name__ == "__main__":
    from core.browser_manager import BrowserManager
    from utils.logger import Logger

    log = Logger("patients")
    manager = BrowserManager(browser_type="chromium", headless=False, logger=log)
    try:
        page = manager.start()
        pd = SurgeryDesign(page,logger=log)
        print(pd.upload_file())

    finally:
        manager.close()