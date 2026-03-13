from typing import Any, Optional


class BasePage:
	"""基础页面类（Playwright 风格），封装常用页面操作。

	说明：
	- 使用 Playwright 同步 API（page.locator(selector)）作为底层定位方式；
	- 初始化时传入 `driver`（Playwright 的 Page）和 `logger`；后续方法通过 `self.logger` 记录日志；
	- 方法中的 `locator` 参数为字符串（selector 或 name），直接传入给 `page.locator()`。
	"""

	def __init__(self, driver: Any, logger: Optional[Any] = None):
		self.driver = driver
		self.logger = logger

	def _get_locator(self, selector: str):
		"""返回 Playwright 的 Locator 对象。"""
		if not isinstance(selector, str):
			raise ValueError("selector must be a string for Playwright locator")
		return self.driver.locator(selector)

	def click(self, selector: str) -> bool:
		"""点击元素。selector 为 Playwright 支持的选择器字符串。"""
		try:
			el = self._get_locator(selector)
			el.click()
			if self.logger:
				self.logger.info(f"Clicked element: {selector}")
			return True
		except Exception as e:
			if self.logger:
				self.logger.error(f"Click failed for {selector}: {e}")
			return False

	def type_text(self, selector: str, text: str, clear_first: bool = True) -> bool:
		"""在元素中输入文本。使用 Locator.fill() 来设置值。"""
		try:
			el = self._get_locator(selector)
			if clear_first:
				try:
					el.fill("")
				except Exception:
					pass
			el.fill(text)
			if self.logger:
				self.logger.info(f"Typed text into {selector}: {text}")
			return True
		except Exception as e:
			if self.logger:
				self.logger.error(f"Type text failed for {selector}: {e}")
			return False

	def send_keys(self, selector: str, keys: str) -> bool:
		"""向元素发送按键（例如回车或组合键），使用 Locator.press()."""
		try:
			el = self._get_locator(selector)
			el.press(keys)
			if self.logger:
				self.logger.info(f"Sent keys to {selector}: {keys}")
			return True
		except Exception as e:
			if self.logger:
				self.logger.error(f"Send keys failed for {selector}: {e}")
			return False

	def get_alert_text(self, timeout: int = 5000, accept: bool = False) -> Optional[str]:
		"""等待并获取弹窗文本（Dialog），timeout 毫秒。"""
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
