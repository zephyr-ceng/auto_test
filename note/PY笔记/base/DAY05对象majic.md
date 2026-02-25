## AY06majic

1. ### 内置成员

   ```ini
   class Demo():
       def say(self):
           print("是个方法")
   obj = Demo()
   res1 = Demo.__dict__ 		:获取当前类的所属成员
   res2 = obj.__dict__ 		:获取当前对象的所属成员
   res3 = Demo.__doc__ 		:获取当前类的文档信息
   res4 = obj.__doc__ 			:获取当前对象的文档信息
   res5 = Demo.__bases__ 		:获取继承的父类列表
   res6 = Demo.__mro__ 		:获取当前类的继承链 
   ```

2. ### 魔术方法

   ```python
   class Person():
       # 构造方法 __new__(cls,*args),实例化后自动触发，在__init__前触发
       # 用于管理控制对象创建的过程
       def __new__(cls,*args):
           print(*args)
           return object.__new__(cls)
       
       # 初始化方法，__init__(self),实例化后自动触发
       # 用于成员属性的赋值，方法的创建，打开或创建资源
       def __init__(self):
           pass
   
       print('*******************************************')
       # 把对象当做函数调用时自动触发
       # 用于归纳类或对象的操作步骤，方便调用
       def __call__(*args,**kwargs):
           pass
   
       # 可以代替对象使用len()函数，并返回一个指定的整形(list可换)
       def __len__(self):
           return len(self.str)
       
       # 此方法可代替对象进行str或者print的字符串信息返回，转换为适合人阅读的形式
       def __str__(self) -> str:
           return '可返回任意str脚本'
   
       # 替代str返回、转换为解释器读取形式 
       def __repr__(self) -> str:
           pass
       
       # __bool__转换对象时自动触发，代替对象进行bool对象转换
       def __bool__(self):
           pass
   
       print('*******************************************')
   
       # 析构方法，__del__(self)，实例销毁后触发，程序执行玩后、删除后均可触发
       # 用于关闭或释放对象创建时打开或创建的一些资源
       def __del__(self):
           pass
   ```

3. ### 成员相关魔术方法，管理对象的成员

   ```python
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
        # 定义用户试图获取一个不存在的属性时的行为
       def __getattr__(self,name):
           pass
       
       # __getattribute__ 获取对象成员时自动触发，无论成员存在与否，
       # self 接收对象，item接收当前访问的成员名称,禁止使用 对象.成员 会触发递归
       # 只能使用object.__getattrbute__获取对象成员
       # 防止访问不存在的成员时报错，可以为不存在的成员赋值
       # 定义该类的属性被访问时的行为，访问对象属性或方法时，首先调用的方法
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
   ```

4. python类中的内置属性

   
   
5. 设计模式