# 测试方法(案例)调用
import HtmlTestRunner
import unittest
import os
from test_assert import TestLogin

# 1、实例化对象
suite = unittest.TestSuite()

# 2、添加测试用例
# suite.addTest(TestDemo('test_method1'))
# suite.addTest(TestDemo('test_method2'))
# suite.addTest(TestDemo('test_method3'))

suite.addTest(unittest.makeSuite(TestLogin))  # 一次导入测试用例

# filepath = r'Framework/unittest'
filepath = os.path.dirname(os.path.abspath(__file__))
suite2 = unittest.TestLoader().discover(filepath, 'test_assert.py')  # 按文件添加测试用例
# .discover(filepath,test_*.py)
# filepath为用例的文件路径和文件名,test_*.py代表当前目录下的所有test开头的测试文件

# 3、实例化运行对象并执行套件
runner = unittest.TextTestRunner()
runner.run(suite2)  # 无HTML报告

# 带HTML测试报告的套件
file_test = r"reports/"
h = HtmlTestRunner.HTMLTestRunner(output=file_test, report_name='test')  # 生成测试报告
h.run(suite)
