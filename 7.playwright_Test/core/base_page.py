from typing import Any, Optional


class BasePage:
    """Base page object helpers for Playwright sync API."""

    def __init__(self, driver: Any, logger: Optional[Any] = None):
        self.driver = driver
        self.logger = logger

    def _get_locator(self, selector: str):
        if not isinstance(selector, str):
            raise ValueError("selector must be a string for Playwright locator")
        return self.driver.locator(selector)

    def click(self, selector: str) -> bool:
        try:
            self._get_locator(selector).click()
            if self.logger:
                self.logger.info(f"Clicked element: {selector}")
            return True
        except Exception as e:
            if self.logger:
                self.logger.error(f"Click failed for {selector}: {e}")
            return False

    def click_nth(self, selector: str, index: int = 0) -> bool:
        """ 获取指定元素集合后，点击指定的子元素，从0开始 """
        try:
            if index < 0:
                raise ValueError("index must be >= 0")
            self._get_locator(selector).nth(index).click()
            if self.logger:
                self.logger.info(f"Clicked nth element: {selector}[{index}]")
            return True
        except Exception as e:
            if self.logger:
                self.logger.error(f"Click nth failed for {selector}[{index}]: {e}")
            return False

    def click_by_text(self, selector: str, text: str) -> bool:
        """ 获取指定元素集后，按文本过滤并点击第一个元素 """
        try:
            self._get_locator(selector).filter(has_text=text).first.click()
            if self.logger:
                self.logger.info(f"Clicked by text: {selector}, text={text}")
            return True
        except Exception as e:
            if self.logger:
                self.logger.error(f"Click by text failed for {selector}, text={text}: {e}")
            return False

    def type_text(self, selector: str, text: str, clear_first: bool = True) -> bool:
        """  """
        try:
            el = self._get_locator(selector)
            if clear_first:
                el.fill('')
            el.fill(text)
            if self.logger:
                self.logger.info(f"Typed text into {selector}: {text}")
            return True
        except Exception as e:
            if self.logger:
                self.logger.error(f"Type text failed for {selector}: {e}")
            return False

    def send_keys(self, selector: str, keys: str) -> bool:
        try:
            self._get_locator(selector).press(keys)
            if self.logger:
                self.logger.info(f"Sent keys to {selector}: {keys}")
            return True
        except Exception as e:
            if self.logger:
                self.logger.error(f"Send keys failed for {selector}: {e}")
            return False

    def count_elements(self, selector: str) -> int:
        """ 获取指定元素的元素数量 """
        try:
            count = self._get_locator(selector).count()
            if self.logger:
                self.logger.info(f"Count elements for {selector}: {count}")
            return int(count)
        except Exception as e:
            if self.logger:
                self.logger.error(f"Count elements failed for {selector}: {e}")
            return 0

    def get_alert_text(self, timeout: int = 5000, accept: bool = False) -> Optional[str]:
        try:
            dialog = self.driver.wait_for_event("dialog", timeout=timeout)
            text = dialog.message
            if self.logger:
                self.logger.info(f"Dialog text: {text}")
            if accept:
                try:
                    dialog.accept()
                    if self.logger:
                        self.logger.info("Dialog accepted")
                except Exception as e:
                    if self.logger:
                        self.logger.error(f"Failed to accept dialog: {e}")
            return text
        except Exception as e:
            if self.logger:
                self.logger.error(f"Get dialog text failed: {e}")
            return None
