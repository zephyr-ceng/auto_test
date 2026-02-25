## DAY03_unittest

1. 基础

   ```ini
   
   TestCase: 测试用例
   TestSuite: 测试套件，管理组装多个TestCase 需要逐个添加
   TestTestRunner: 测试执行TestSuite
   TestLoader: 补充testSuite,一次导入所有
   Fixture : 测试夹具 ，在TestCase中，在每个方法前都会执行的内容
       方法:   
           def setup(self):
               pass
           def teardown(self):
               pass
       类:
           类方法前执行:
           def setupclass(cls):
               pass
           类方法后执行:
           def teardownclass(cls):
               pass
       模块:
           def setupModule():
               pass
           def teatdownModule():
               pass
   
   ```
   
2. 断言

   <img src="img.assets/assert-16467075472019.png"/>

   

3. 完整的步骤

   ```python
   import HtmlTestRunner
   import unittest
   from test_assert import TestLogin		# 测试用例
   
   # 实例化对象
   suite = unittest.TestSuite()
   
   # 添加测试用例
   suite.addTest(unittest.makeSuite(TestLogin))  # 一次导入测试用例
   """
   # suite.addTest(TestDemo('test_method1'))		# 按类中的测试方法导入
   # filepath = os.path.dirname(os.path.abspath(_))
   # suite2 = unittest.TestLoader().discover(filepath, 'test_assert.py')  # 按文件添加测试用例
   """
   # 实例化运行对象运行测试套件
   runner = unittest.TextTestRunner()
   runner.run(suite)
   
   # 带测试报告
   file_test = r"Framework/unittest/reports/test.html"
   h = HtmlTestRunner.HTMLTestRunner(output=file_test, report_name='test')  # 生成测试报告
   h.run(suite)
   ```
   
   
   
3. 参数化 

   ```python
   import unittest
   import HtmlTestRunner
   import parameterized    # 参数化传递
   import math
   
   # parameterized 参数化传递，将数据存放一起，逐个传递到测试用例中测试
   class test_pa(unittest.TestCase):
       @parameterized([
           (2, 2, 4),
           (2, 3, 8),
           (1, 9, 1),
           (0, 9, 0),
       ])
       def test_pow(self,base, exponent, expected):
           self.assertEqual(math.pow(base, exponent), expected)
   ```
   
   