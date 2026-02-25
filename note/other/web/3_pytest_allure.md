## pytest + allure

### pytest使用：

```ini
pytest模块
    执行： pytest -console path/xxx.py -m=ios         --> -m=ios 表示执行标记为ios的测试用例
          pytest -console path/xxx.py::test_method   --> 执行某个名为test_xxx的用例
          "main" pytest.main("-console" xxx.py)
    基本使用：1、测试文件以 test 开头 2、测试类以 test 开头，无 init 方法
             3、测试函数以 test 开头 4、断言 assert 即可
    console：-v 每个测试函数的结果
             -q 整体测试结果
             -s 显示print输出
             -x 在第一个失败处退出

    参数化：@pytest.mark.parametrize("a, b, c", dm)	:dm是对应的数据文件，读取json,csv,yaml 等文件的字典、列表
            mark的其他参数：@pytest.mark.skip:   	: 跳过这个测试用例（skipif 满足条件执行）
                           @pytest.mark.xfail  	 : 标记这个测试用例为（xfailed）失败 成功为 (xpassed) 失败
                           @pytest.mark.ios  	 : 自定义标记 为 ios 
    fixture==前置+后置
    fixture的使用： @pytest.fixture()  			 : 使用场景：如数据库链接、关闭等一次性操作,登录、打开浏览器等
                    scope参数：function , class , module(py模块文件) , package(测试包) , 
                              session（表示所有测试的最开始和结束后执行一次） 
```

```python
import allure
import pytest
@allure.feature("test_mark1")
@pytest.mark.parametrize("a,b,expected", date)
def test_mark1(a, b, expected):
    """ 带参数化的测试用例 , date 可以是一个文件读取函数"""
    s = b + a
    assert s == expected


# 依赖关系的处理
@pytest.mark.dependency(name='admin_login')		# 被依赖方法前加
@pytest.mark.dependency(depends=["admin_login"],scope='module')
```

```ini
# .ini 文件配置 在测试目录新建pytest.ini
[pytest]
markers=smoke:冒烟测试用例
	bvt: bvt 测试用例
	online: 正式环境运行的用例
```



### allure的使用:

```ini
cmd执行：
	1、pytest xxx/test*.py --alluredir report/xml     --> 运行测试      report/xml --> 中间文件（json）的保存目录
	2、allure serve report/xml                             --> 生成在线报告      传递json原始数据文件
	3、allure generate report/xml -o report/html --clean   --> 生成离线报告  
相关参数：
        @allure.fixture("xxxx")     --> 标注主要功能模块
        @allure.story("XXX")        --> 子目录  --> 用例名称
        @allure.severity("")        --> 重要级别              
        @allure.step("")            --> 步骤
        severity: Blocker(中断，无响应)、Critical(功能点缺失)、Normal(普通缺陷,计算错误)、Minor(次要，UI界面错误)、Trivial(轻微，无提示)
```

<img src="img.assets/allure-164670761828930.png"/>

![image-20220316105454162](img.assets/image-20220316105454162.png)