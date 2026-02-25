## DAY03函数

1. ### 基本

   - 内置函数；标准库函数；第三方库；自定义函数

   - 核心点：

     - def 函数名 ([参数列表])：

       ​	语句块

     - ```python
       def print_models(unprinted_designs, compledted_models):
           """模拟打印每个设计，直到没有未打印的设计为止
               打印每个设计后，都将其移到列表completed_models中
           """
           while unprinted_designs:
               current_design = unprinted_designs.pop()
               # 模拟根据设计打印制作3D打印模型的过程
               print("Printing model: " + current_design)
               compledted_models.append(current_design)
       
       def show_completed_models(comleted_models):
           """显示打印好的所有模型"""
           print("\nThe following models have been printed:")
           for completed_model in comleted_models:
               print(completed_model)
       unprinted_designs = ['iphone case','robot pendant','dodecaheron']
       completed_models = []
       print_models(unprinted_designs,completed_models)
       show_completed_models(completed_models)
       ```
     
       
     
     - 在函数中的形参可以使用元组来定义不定长参数：
     
       - def print_user_info( name ,  age  , * hobby, sex = '男' , **kwargs):
       - "*hobby" ：表示普通关键字参数收集，元组形式
       - "**kwargs" ：表示关键字参数收集

2. ### 传递参数

   - 不可变对象：int、float、字符串、元组、布尔值
   - 可变对象：列表、字典、集合、自定义的其他可变对象
   - 变量的作用域：全局变量，局部变量
     - 在函数内定义全局变量使用global关键字定义
     - 在内函数中使用上一层函数的局部变量nonlocal关键字定义
   - 浅拷贝  copy()  只拷贝对象的引用 
   - 深拷贝 deepcopy()  对象的内存一块儿拷贝，修改子对象不会影响源对象

   

3. ### **递归函数**：重复调用

4. ### **回调函数**：传递的参数有一个为函数

5. ### **闭包函数**：在外函数中返回了内函数，可以保护外函数中的局部变量

   - ```python
     def person():
         money = 0 #定义的局部变量
         def work():
             nonlocal money
             money += 100
             print(money)
         return work
     res = person()
     res() #res() = work()
     res()
     # 此时就不能对money这个局部变量进行操作
     ```

     

6. ### **匿名函数**

   - lambda表达式，声明匿名函数：lambda 参数：表达式；例如：lambda x,y：x+y
   - lambda 参数列表：真 if 表达式判断 假
   - eval() 将字符串当成有效的表达式来求职并返回计算结果
   - eval(source[global[local]]) ->calue
   - 

7. ### **迭代器**  iterator

   - 迭代器可以记住访问遍历的位置的对象
   - 从第一个元素依次访问到最后，不能后退
   - next() 函数调用，调用一次返回一次下一个值
   - list() 取出所有的迭代器；for 循环

   ```python
   """ 
   iter() 将可迭代的对象转为迭代器对象，可迭代对象：str list tup;e dict range...
   """
   f = ['a','b','c','d']
   r = iter(f)
   print(next(r))  # 取出第一个迭代器对象
   print(next(r))  # 取出第二个迭代器对象
   print(list(r))  # 取出所有迭代器对象
   ```

   

8. **内置函数**

   ```python
   # range() 生成指定序列；range(start,stop,step)
   	# start:起始位置； stop 结束位置；step 步长
       # 和列表等切片理解
   # 对var列表 每次取4个元素重新组成新的嵌套列表
   var = [2, 4, 6, 8, 6, 9, 12, 15, 24, 28, 32, 36] 
   res = []
   for i in range(0,len(var), 4):
       res.append(var[i:i+4])
   print(res)
   
   # zip() 接受多个可迭代对象，并行迭代 
   
   print("********测试zip()并行迭代")
   	names = ("张三","李四","周五","王八")
       ages = (18,19,20)
       jobs = ("程序员","销售","经理","boos")
       for name,age,job in zip(names,ages,jobs):
       	print("{0}--{1}--{2}".format(name,age,job))
   ```

   

   ```python
   # 数学相关函数
   	# abs() 获取绝对值；pow(x,y) X的Y次幂；
   	# round(number,2) 四舍五入[奇进偶退]，可保留几位小数
   # 进制相关函数
   	# bin() 转换为二进制
       # int() 转换为整形
       # oct() 转换八进制
       # hex() 转换十六进制
   # 高阶函数
   
   
   ```
   
9. ### 其他高阶函数

   ```python
   from functools import reduce
   # 偏函数
   # functools.partial 的作用就是，把一个函数的某些参数给固定住（也就是设置默认值）
   int2 = functools.partial(int, base=2) # 将 int 的参数base设为默认值，二进制转换为十进制
   
   # 高阶函数
   	# sorted(iterable,reverse,key) 排序;iterable可迭代数据，reverse是否翻转key 函数（可以自定义）
       # map(func,iterables)返回新的迭代器，func函数，iterables可迭代对象	 
       # reduce(func,iterables) 将iterables中的数取两位以次放入func中，然后与第三位放入func中
       # filter(func,iterables) 过滤数据，
       
   from functools import reduce
   def t_map():
       """ map函数测试 """
       list1 = ['a','b','c','d']
   	res = list(map(ord,list1))
   	print(res)
   
   def t-reduce():
       """ reduce，sorted 函数测试 """
       list1 = [1,42,656,7,8,2345,2467,436]
       print(sorted(list1))
   	print(sorted(list1,reverse= True))
       sum1 = reduce(lambda x,y:x+y,list1)
   	print(sum1)
   ```
   
   