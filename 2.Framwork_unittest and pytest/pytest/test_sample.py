import pytest
import allure

"""
pytest使用：
    基本使用：1、测试文件以 test 开头 2、测试类以 test 开头，无 init 方法
            3、测试函数以 test 开头 4、断言 assert 即可
    console：-v 每个测试函数的结果
             -q 整体测试结果
             -s 显示print输出
             -x 在第一个失败处退出
    执行： pytest -console path/xxx.py -m=ios  --> -m=ios 表示执行标记为ios的测试用例
          pytest -console path/xxx.py::test_method   --> 执行某个名为test_xxx的用例
          "main" pytest.main("-console" xxx.py)
    参数化：如下 test_mark
            mark的其他参数：@pytest.mark.skip  --> 跳过这个测试用例（skipif 满足条件执行）
                          @pytest.mark.xfail --> 标记这个测试用例为（xfailed）失败 成功为 (xpassed) 失败
                          @pytest.mark.ios --> 自定义标记 为 ios 
    fixture=前置和后置的使用： @pytest.fixture()  --> 使用场景：如数据库链接、关闭等一次性操作,登录、打开浏览器等
                    scope参数：function , class , module(py模块文件) , package(测试包) , 
                              session（表示所有测试的最开始和结束后执行一次） 
allure 的使用：
    pytest -q "xxxx.py" --alluredir "../xxx/xxx/"       --> 产生原始json数据
    allure serve "../xxx/xxx"
"""

""" fixture 基本使用 """
date = [[2, 3, 5], [2, 4, 6]]


@pytest.fixture(scope="module", autouse=True)  # module 模块级别
def set_re():
    """ 结合 yield 使用前后置 """
    print("打开浏览器")
    yield
    print("关闭浏览器")


@allure.feature("test_mark1")
@pytest.mark.parametrize("a,b,expected", date)
def test_mark1(a, b, expected):
    """ 带参数化的测试用例 , date 可以是一个文件读取函数"""
    s = b + a
    assert s == expected


""" fixture 参数传递1 """
data = [[1, 2, 3], [2, 3, 5]]


@pytest.fixture(scope="function", params=data)  # 方法级别
def set_login(request):
    """ params 参数化传递测试 """
    return request.param


@allure.feature("test_mark2")
def test_mark2(set_login):
    print(set_login)
    assert set_login[0] + set_login[1] == set_login[2]


test_user_data = ['linda', 'sai', 'tom']

""" fixture 参数传递方式2 """


@pytest.fixture(scope='module')
def login(request):
    user = request.param
    print('打开首页登陆%s' % user)
    return user


# indirect=True是把login当作函数去执行
@allure.feature("test_cart")
@pytest.mark.parametrize('login', test_user_data, indirect=True)
def test_cart(login):
    user = login
    print('不同用户添加购物车%s' % user)
    assert user != ''


if __name__ == '__main__':
    pytest.main(['-s', '-q', '--alluredir', './report/xml'])
