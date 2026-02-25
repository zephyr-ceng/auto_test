# pytest 测试套件
import pytest
import allure
import page
from time import sleep
from page.page_in import PageIn
from tool.get_driver import GetDriver
from tool.read_yaml import read_yaml


class TestMpLogin:
    # 初始化
    def setup_class(self) -> None:
        # 获取driver
        driver = GetDriver.get_web_driver(page.url_mp)
        # 通过统一入口类获取PageMpLogin对象，通过self.mp可以调用page_mp_login的PageMpLogin类的方法page_login()
        self.mp = PageIn(driver).page_get_page_mp_login()

    # 结束，staticmethod 静态方法，可以不用实例化使用
    def teardown_class(self) -> None:
        # 关闭driver
        GetDriver.quit_web_driver()

    # 测试业务 --> 文章发布依赖使用
    @allure.feature("登录测试")
    @pytest.mark.parametrize("name, code, expect", read_yaml("mp_login.yaml"))
    def test_mp_login(self, name, code, expect):
        # 调用登录业务方法
        self.mp.page_login(name, code)
        sleep(2)
        # pytest断言
        try:
            assert expect == self.mp.page_get_name()
        except Exception as e:
            self.mp.base_get_img()  # 断言失败截图
            raise


if __name__ == '__main__':
    pytest.main(['-q', "test_mp_login.py", '--alluredir', "../report/xml"])
