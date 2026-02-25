# 类的伪装饰器
class Deco:

    def __init__(self, func):
        self._func = func

    def __call__(self, name):
        print('啦啦啦德玛西亚')
        return self._func(name)


@Deco
def f1(name):
    print(f"hello {name}")


f1("张三")


class Outer:
    # 把类当作函数调用时，自动执行的方法
    def __call__(self, func):
        self.func = func  # 将传入的函数传给self.func
        return self.inner  # 返回所调用的函数inner

    def inner(self, name):
        print("11111")
        self.func(name)  # 调用传入的love函数
        print("22222")


@Outer()
def love(name):
    print(f"{name}看电影")


love('ethan')
