import time
from collections import deque
from pathlib import Path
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
        print(self.url)
        self.locators = page_cfg.get("locators")
        self.login_username = shared_cfg.get("username")
        self.login_password = shared_cfg.get("password")
        self.cookies = shared_cfg.get("cookies")
        self.cookies_write_time = shared_cfg.get("cookies_write_time")
        design_cfg = YamlManager(self.logger).read("data/design_page.yaml")
        self.design_url = design_cfg.get("url")
        self.design_locators = design_cfg.get("locators")

        self.responses = deque(maxlen=10)

        if not self.login_username or not self.login_password:
            raise RuntimeError(f"username/password not configured in {config_path}")

    def _refresh_cookies(self) -> None:
        """ 刷新cookies """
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
        self.cookies = new_cookies
        local_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time()))
        self.cookies_write_time = local_time
        self._config.update(self.config_path, {"cookies_write_time": local_time})
        self._config.update(self.config_path, {"cookies": self.cookies})

    def _selector(self, key: str) -> Optional[str]:
        return self.locators.get(key)

    def open_url(self, url) -> None:
        if not url:
            raise RuntimeError("patients url is not configured")
        self._refresh_cookies()
        if self.cookies:
            self.driver.context.add_cookies(self.cookies)
        self.driver.goto(url)
        self.driver.wait_for_load_state("networkidle")
        # self._accept_webgl_ack()

    # todo:只能监听到一个请求
    @staticmethod
    def _file_is_dcm(dcm_dir: str) -> List[str]:
        """ 获取文件目录 """
        target_dir = Path(dcm_dir)
        if not target_dir.is_absolute():
            target_dir = (Path(__file__).resolve().parents[1] / target_dir).resolve()
        if not target_dir.exists() or not target_dir.is_dir():
            raise FileNotFoundError(f"dcm directory not found: {target_dir}")

        dcm_files = [str(f) for f in target_dir.glob("*.dcm")]
        dcm_files.extend([str(f) for f in target_dir.glob("*.DCM")])
        dcm_files = sorted(set(dcm_files))
        if not dcm_files:
            raise FileNotFoundError(f"no .dcm files found in: {target_dir}")
        return dcm_files

    # def _handle_response(self, response):
    #     # 1. 首先匹配统一网关地址
    #     if "/tars/v1/gateway" in response.url:
    #         try:
    #             body = response.json()
    #             print(body)
    #             files = body.get("data", {}).get("files", [])
    #             if files:
    #                 current_status = files[0].get("aiTaskStatus")
    #                 patient_name = body.get("data", {}).get("name")
    #                 self.responses.append(current_status)
    #                 print(f"检测到网关响应 | 患者: {patient_name} | 状态: {current_status}")
    #                 if current_status == 2:
    #                     print("🎉 AI 任务处理成功！")
    #                     if self.logger:
    #                         self.logger.info(f"检测到网关响应 | 患者: {patient_name} | 状态: {current_status}")
    #                         self.logger.info(f"AI 任务处理成功！")
    #         except Exception as e:
    #             print(e)
    #
    # def is_ai_status(self, target_status=2, timeout_ms=50000):
    #     # 设置监听
    #     self.driver.on('response', self._handle_response)
    #     start_time = time.time()
    #     try:
    #         for _ in range(120):  # 轮询检查 120 次，每次 1 秒
    #             if target_status in self.responses:  # 假设 2 是你想要的成功状态
    #                 return True
    #             page.wait_for_timeout(1000)
    #         print(f"最终捕获的所有状态序列: {self.responses}")
    #     finally:
    #         self.driver.remove_listener('response', self._handle_response)
    #         print(f"监控结束。捕获状态流: {self.responses}")
    #     return False

    def _handle_response(self, response):
        """响应拦截函数"""
        # 1. 匹配网关地址并确保是 POST 请求
        if "/tars/v1/gateway" in response.url:
            try:
                body = response.json()
                # 使用更安全的路径解析
                data = body.get("data") or {}
                files = data.get("files", [])

                if files:
                    current_status = files[0].get("aiTaskStatus")
                    patient_name = data.get("name", "未知")

                    # 记录状态
                    self.responses.append(current_status)

                    # log_msg = f"📡 捕获状态 | 患者: {patient_name} | 状态: {current_status}"
                    # print(log_msg)
                    # 判定终态：2 为成功
                    if current_status == 2:
                        log_msg = f"📡 捕获状态 | 患者: {patient_name} | 状态: {current_status}"
                        print("🎉 AI 任务处理成功！")
                        if self.logger:
                            self.logger.info(log_msg)
            except Exception as e:
                # 仅在调试阶段打印，避免轮询过程产生过多干扰信息
                print(e)
                pass

    def is_ai_status(self, target_status=2, timeout_ms=60000 * 3):
        """持续监听判定函数"""
        # 1. 注册监听
        self.driver.on('response', self._handle_response)
        start_time = time.time()
        timeout_sec = timeout_ms / 1000  # 将毫秒转为秒

        try:
            # 2. 动态轮询检查
            while time.time() - start_time < timeout_sec:
                # 检查最新捕获的状态是否包含目标值
                if target_status in self.responses:
                    print(f"最终捕获的状态序列: {list(self.responses)}")  # 转list打印
                    return True
                # Playwright 推荐的非阻塞等待（500ms 检查一次，响应更快）
                self.driver.wait_for_timeout(500)

        finally:
            # 3. 核心：无论成功、失败或超时，必须移除监听器，否则下次调用会产生重复日志
            self.driver.remove_listener('response', self._handle_response)

        return False

    def upload_file(self, dcm_dir: str, ct_name: str, timeout_seconds: int = 300000, target_status: int = 2) -> bool:
        if not self.design_url:
            raise RuntimeError("design url is not configured in data/design_page.yaml")
        self.open_url(self.design_url)
        dcm_files = self._file_is_dcm(dcm_dir)

        # 传入文件等待解析
        import_data = self.design_locators.get("import_data")
        import_model = self.design_locators.get("import_model")
        if not import_data or not import_model:
            raise RuntimeError("cannot find import data or import model on current page")
        self.click(import_data)
        with self.driver.expect_file_chooser(timeout=5000) as chooser_info:
            self.click(import_model)
            # import_model_button.first.click(force=True)
        chooser_info.value.set_files(dcm_files)
        self.driver.wait_for_timeout(500)

        # 解析完成触发上传
        input_name = self.design_locators.get(
            "input_name") or "input[placeholder='\u8f93\u5165\u6a21\u578b\u540d\u79f0']"
        confirmed_btn = self.design_locators.get("confirmed_btn")
        if not confirmed_btn:
            raise RuntimeError("cannot find `confirmed_btn` in modal")

        name_input_locator = self.driver.locator(input_name)
        deadline = time.time() + 60
        while time.time() < deadline and name_input_locator.count() <= 0:
            self.driver.wait_for_timeout(500)
        if name_input_locator.count() <= 0:
            raise RuntimeError("cannot find model-name input after selecting files")

        name_input_locator.first.click(force=True)
        name_input_locator.first.fill(ct_name)
        name_input_locator.first.press("Enter")
        self.driver.wait_for_timeout(300)
        self.click(confirmed_btn)

        status = self.is_ai_status(target_status=target_status)
        return status


if __name__ == "__main__":
    from core.browser_manager import BrowserManager
    from utils.logger import Logger

    log = Logger("patients")
    manager = BrowserManager(browser_type="chromium", headless=False, logger=log)
    try:
        page = manager.start()
        pp = PatientsPage(page, log)
        print(pp.upload_file("data/dicom/wujia", '术前CT'))
        # pp.create_patient_invalid('test')
    finally:
        manager.close()
