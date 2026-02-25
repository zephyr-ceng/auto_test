# assert 断言的使用
import unittest


class TestLogin(unittest.TestCase):
    """ fixture 夹具 & assert 断言 的使用"""
    def setUp(self) -> None:            # 每个测试方法执行前都调用
        print('测试前')

    def tearDown(self) -> None:         # 在每个测试之后调用
        print('测试后')

    @classmethod
    def setUpClass(cls) -> None:        # 类的前后调用
        print('打开浏览器……')

    @classmethod
    def tearDownClass(cls) -> None:
        print('关闭浏览器……')

    # 测试用例
    def test1(self):
        self.assertEqual('登录成功', 'admin')       # 断言：'登陆成功' == 'admin'

    def test2(self):
        self.assertEqual('admin', 'admin')

    def test3(self):
        self.assertNotEqual('ad', 'admin')
