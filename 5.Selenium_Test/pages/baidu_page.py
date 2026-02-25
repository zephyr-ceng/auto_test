import time
from selenium.webdriver.common.keys import Keys
from utils.driver_manager import DriverManager
from utils.logger import *
from pages.base_page import BasePage
from pages.locator_manager import LocatorManager

class BaiduPage(BasePage):
    def __init__(self, driver,logger_name):
        super().__init__(driver,'baidu_login',logger_name)
        self.locator_element = LocatorManager(logger_name)
        self.logger = get_logger(logger_name)
        # self.Base_Element = BaseElement

    def run_baidu_homepage(self,url):
        try:
            self.logger.info("百度首页开始访问")
            # print("百度首页开始访问")
            self.preprocess_url(url)
            self.open_url(url)
            self.sleep(2)
            self.take_screenshot()
            return True
        except Exception as e:
            self.logger.error(e)
            print(e)


    def run_perform_search(self,url:str,keyword:str):
        """
        执行搜索操作
        Args:
            keyword (str): 搜索关键词，默认为"selenium自动化测试"
        Returns:
            bool: 搜索是否成功
            keyword: 搜索内容
            url: 地址
        """
        try:
            self.logger.info("百度首页开始访问")
            # print("百度首页开始访问")
            self.preprocess_url(url)
            self.open_url(url)
            self.logger.info(f"开始搜索: {keyword}")
            print(f"开始搜索: {keyword}")
            self.take_screenshot()
            locator = self.locator_element.get_locator(self.page_name,'search_input')
            search_input = self.find_element(locator) # 定位元素
            self.logger.info(f"查找元素{search_input}")
            print(f"元素为{search_input}")

            if search_input:
                # 清空搜索框
                search_input.clear().send_keys(keyword).send_keys(Keys.ENTER)
                # TODO: enter按键无法输入，logger日志仅远程的日志未合并，所以无法获取搜索结果
                self.take_screenshot()
                self.logger.info("已触发搜索")
                locator = self.locator_element.get_locator(self.page_name,'search_results')

                ele = self.find_element(locator)
                self.take_screenshot() # 截图
                # 检查搜索结果页面
                current_title = self.get_title()
                if keyword in current_title and len(ele)>1:
                    self.logger.info(f"搜索成功，页面标题: {current_title}")
                    self.logger.info(f"搜索结果有：{ele}")
                    print(f"搜索成功，页面标题: {current_title}")
                    print(f"搜索结果：{ele}")
                    return True
                else:
                    self.logger.warning(f"搜索后标题异常: {current_title}")
                    return False
            else:
                self.logger.error("搜索框未找到")
                return False

        except Exception as e:
            self.logger.error(f"搜索操作失败: {e}")
            return False


if __name__ == "__main__":
    # 配置
    VM_CONFIG = {"ip": "192.168.58.128", "port": 5555, "retries": 5}  # 你的虚拟机IP

    client = DriverManager(VM_CONFIG["ip"], VM_CONFIG["port"], VM_CONFIG["retries"])  # 实例化DriverManager

    try:
        if client.connect_with_retry():
            baidu_page = BaiduPage(client.get_driver())
            # client.get_driver().find_element(By.NAME, "search_input").click()
            # 执行多个测试
            test_urls = ["https://www.baidu.com"]

            for url in test_urls:
                # baidu_page.run_baidu_homepage(url)
                baidu_page.run_perform_search(url,"selenium测试")
                time.sleep(2)  # 间隔2秒
    finally:
        client.close()