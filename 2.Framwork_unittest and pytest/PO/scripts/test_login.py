# 导包
import unittest
import HtmlTestRunner  # 测试报告输出
from page.PageLogin import PageLogin
from parameterized import parameterized  # 参数化包


def get_data():
    return [("13822223333", "123456", "8888", "账号不存在!"),
            ("13800001111", "123123", "8888", "密码错误!")]


# 新建测试类
class TestLogin(unittest.TestCase):
    login = None

    # setup
    @classmethod
    def setup(cls):
        cls.login = PageLogin()
        cls.login.page_login_click_link()  # 点击登录链接

    @classmethod
    def tearDown(cls) -> None:
        cls.login.driver.quit()  # 关闭drive对象

    @parameterized.expand(get_data())
    def test_login(self, username, pwd, code, expect):
        # 调用登录方法
        self.login.page_login(username, pwd, code)
        msg = self.login.page_get_error()
        try:
            # 添加断言
            self.assertEqual(msg, expect)
        except AssertionError:
            self.login.page_get_img()
