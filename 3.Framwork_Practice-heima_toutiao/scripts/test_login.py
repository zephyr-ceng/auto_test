
# 登录测试的 unittest套件
import unittest
import HtmlTestRunner
from test_mp_login import TestMpLogin

# 实例化
suite = unittest.TestSuite()

# 添加测试用例
suite.addTest(unittest.makeSuite(TestMpLogin))

# 运行测试套件并生成测试报告
file_test = r"../report/"
h = HtmlTestRunner.HTMLTestRunner(output=file_test, report_name='test')      # 生成测试报告
h.run(suite)
