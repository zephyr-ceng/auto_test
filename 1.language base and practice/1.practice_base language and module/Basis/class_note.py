class Person():
    name = '名字'
    age = 'age'
    sex = '男'
    
    def __init__(self,name,age,sex) -> None:
        self.name = name
        self.age = age
        self.sex = sex
        print(self.name,self.age,self.sex)

    def say(self):
        print('谈谈理想')
    
    def sing(self):
        print('高歌一曲')
    
    # __getattribute__ 获取对象成员时自动触发，无论成员存在与否，
    # self 接收对象，item接收当前访问的成员名称,禁止使用 对象.成员 会触发递归
    # 只能使用object.__getattrbute__获取对象成员
    # 防止访问不存在的成员时报错，可以为不存在的成员赋值
    def __getattribute__(self, item):
        # 获取对象的属性值
        print(object.__getattribute__(self,item))
        # return 'abc'

    # __setattr__ 给对象的成员赋值操作时会自动触发
    # 可以限制或管理对象成员的添加
    def __setattr__(self, key,value) -> None:
        # 给对象成员赋值时需借用 object.__setattr__(self,key,value)
        pass

    # 删除对象成员时删除，删除时借用object.__delattr__
    # 限制对象成员的删除，删除不存在的对象时报错
    def __delattr__(self, __name: str) -> None:
        pass

zs = Person('张三',120,'男')
print(zs.name)