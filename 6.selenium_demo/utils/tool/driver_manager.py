import os
import requests
import time
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
# from utils.logger import *
from utils.tool.logger_manager import SimpleLogger
from utils.tool.path_manager import SavePath


class DriverManager:
    def __init__(self, vm_ip, vm_port, max_retries=3):
        self.vm_ip = vm_ip
        self.vm_port = vm_port
        self.max_retries = max_retries
        self.driver = None
        self.logger = SimpleLogger('driver_remote')

    def check_server_ready(self):
        """检查Selenium Server是否就绪"""
        status_url = f"http://{self.vm_ip}:{self.vm_port}/wd/hub/status"  # selenium server 服务地址
        # 发送get请求测试服务器状态
        try:
            response = requests.get(status_url, timeout=5)
            if response.status_code == 200:
                status_data = response.json()
                return status_data.get("value", {}).get(
                    "ready", False
                )  # 返回服务器就绪状态
            return False
        except (
            requests.exceptions.RequestException
        ):  # requests.exceptions.RequestException 属于requests 的异常基类
            return False

    def connect_with_retry(self):
        """带重试的连接"""
        for attempt in range(self.max_retries):
            self.logger.info(f"连接尝试 {attempt + 1}/{self.max_retries}")
            # print(f"连接尝试 {attempt + 1}/{self.max_retries}") # 显示当前尝试次数

            # 检查服务器状态
            if not self.check_server_ready():
                # print("服务器未就绪，等待5秒...")
                self.logger.warning("服务器未就绪，等待5秒...")
                time.sleep(5)
                continue

            try:
                options = webdriver.ChromeOptions() # chrome 内核
                # options.add_argument("--headless")  # 无头模式，不显示GUI
                # options.add_argument("--no-sandbox")
                # options.add_argument("--disable-gpu")

                options.add_argument("--start-maximized")
                options.add_argument("--no-sandbox")

                # 强制开启 GPU / WebGL
                options.add_argument("--enable-gpu-rasterization")
                options.add_argument("--enable-zero-copy")
                options.add_argument("--ignore-gpu-blocklist")
                options.add_argument("--enable-webgl")
                options.add_argument("--enable-accelerated-2d-canvas")

                # 反 webdriver 检测（重要）
                options.add_experimental_option("excludeSwitches", ["enable-automation"])
                options.add_experimental_option("useAutomationExtension", False)


                options.add_argument("--window-size=1920,1080")
                options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})

                self.driver = webdriver.Remote(
                    command_executor=f"http://{self.vm_ip}:{self.vm_port}/wd/hub",
                    options=options,
                )

                print("连接成功")
                self.logger.info("连接成功")
                return True

            except WebDriverException as e:
                print(f"连接失败: {e}")
                self.logger.error(f"连接失败: {e}")
                if attempt < self.max_retries - 1:
                    wait_time = (attempt + 1) * 3
                    # print(f"等待{wait_time}秒后重试...")
                    self.logger.warning(f"等待{wait_time}秒后重试...")
                    time.sleep(wait_time)

        return False

    def get_driver(self):
        """获取driver实例 retval: driver实例"""
        if self.driver is None:
            self.logger.warning("driver 未初始化，请先调用 connect_with_retry 方法建立连接")
            raise RuntimeError(
                "driver 未初始化，请先调用 connect_with_retry 方法建立连接"
            )
        return self.driver

    def driver_get_cookies(self):
        try:
            self.logger.info(f"获取当前页面的cookies")
            return self.driver.execute_cdp_cmd('Network.getAllCookies', {})
        except WebDriverException as e:
            self.logger.info(f'获取cookies失败{e}')

    def close(self):
        """关闭连接"""
        if self.driver:
            self.driver.quit()
            self.logger.info("连接已关闭")
            print("连接已关闭")


# 使用示例

class LocalDriverManager:
    """Local WebDriver manager for tests that run on the current machine."""

    def __init__(self, browser=None, headless=None, logger_name="driver_local"):
        folder = SavePath()
        self.browser = (browser or folder.get("selenium", "browser", "chrome")).lower()
        if headless is None:
            headless = folder.get("selenium", "headless", "false").lower() == "true"
        self.headless = headless
        self.driver = None
        self.logger = SimpleLogger(logger_name)

    def _build_chrome_options(self):
        options = webdriver.ChromeOptions()
        if self.headless:
            options.add_argument("--headless=new")
        options.add_argument("--start-maximized")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        return options

    def connect(self):
        if self.browser != "chrome":
            raise ValueError(f"Unsupported local browser: {self.browser}")

        options = self._build_chrome_options()
        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(
            int(SavePath().get("selenium", "implicit_wait", "10"))
        )
        self.driver.set_page_load_timeout(
            int(SavePath().get("selenium", "page_load_timeout", "30"))
        )
        self.logger.info("Local Chrome WebDriver started")
        return True

    def get_driver(self):
        if self.driver is None:
            raise RuntimeError("Local WebDriver is not initialized. Call connect() first.")
        return self.driver

    def close(self):
        if self.driver:
            self.driver.quit()
            self.logger.info("Local Chrome WebDriver closed")
            self.driver = None


# if __name__ == "__main__":
#     # 配置
#     VM_CONFIG = {"ip": "192.168.58.128", "port": 5555, "retries": 5}  # 你的虚拟机IP
#
#     client = DriverManager(VM_CONFIG["ip"], VM_CONFIG["port"], VM_CONFIG["retries"])
#
#     try:
#         if client.connect_with_retry():
#             # 执行多个测试
#             test_urls = ["https://www.baidu.com", "https://www.bilibili.com"]
#
#             for url in test_urls:
#                 client.run_test(url)
#                 time.sleep(2)  # 间隔2秒
#     finally:
#         client.close()
