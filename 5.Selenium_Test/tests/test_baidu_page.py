import pytest
from utils.driver_manager import DriverManager
from utils.logger import *
from utils.path_config import SavePath
from pages.baidu_page import BaiduPage

@pytest.fixture(scope="function")
def driver():
    """ 获取driver实例 """
    folder = SavePath()
    ip = folder.get('environment', 'ip')
    port = folder.get('environment', 'port')
    retry = folder.get('environment', 'retry')
    print(ip,port,retry)
    client = DriverManager(ip,port,int(retry)) # 实例化
    try:
        if client.connect_with_retry():
            print("driver获取")
            yield client.get_driver()
        else:
            pytest.skip("无法连接远程服务器")
    finally:
        client.close()

class TestBaidu:
    # def __init__(self):
    #     self.logger_name = 'baidu_test'
    #     self.logger = get_logger(self.logger_name)
    """百度搜索测试 - 只包含一个测试用例"""
    @pytest.fixture(scope="function", autouse=True)
    def setup_driver(self,driver):
        """测试前置：初始化浏览器"""
        # self.logger.info("开始测试")
        print("开始测试")
        yield BaiduPage(driver,'baidu_test')
        # self.logger.info("测试结束")
        print("测试结束")

    # @pytest.fixture(scope="function")
    def test_01_open_homepage(self, setup_driver):
        try:
            baidu_page = setup_driver
            baidu_page.run_baidu_homepage("https://x.finetool.cn/login")
        except Exception as e:
            # self.logger.error(e)
            raise e

    def test_02_baidu_search(self, setup_driver):
        try:
            baidu_page = setup_driver
            res =  baidu_page.run_perform_search("https://baidu.com","selenium 测试")
            assert res is True,f"搜索测试成功"
        except Exception as e:
            # self.logger.error(e)
            raise
