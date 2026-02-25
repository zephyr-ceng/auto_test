import pytest
from utils.driver_manager import DriverManager
from utils.logger import *
from utils.path_config import SavePath
from pages.finetool_login import Login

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

class TestLogin:
    """百度搜索测试 - 只包含一个测试用例"""
    @pytest.fixture(scope="function", autouse=True)
    def setup_driver(self,driver):
        """测试前置：初始化浏览器"""
        info("开始测试")
        print("开始测试")
        yield Login(driver)
        info("测试结束")
        print("测试结束")

    # @pytest.fixture(scope="function")
    # def test_01_open_homepage(self, setup_driver):
    #     try:
    #         page = setup_driver
    #         page.open_homepage("https://x.finetool.cn/login")
    #     except Exception as e:
    #         error(e)
    #         raise e

    @pytest.mark.parametrize('user_name,password',[('admin','ft@202503')])
    def test_01_login(self,setup_driver,user_name,password):
        page_login = setup_driver
        page_login.login('https://x.finetool.cn/login',user_name,password)

