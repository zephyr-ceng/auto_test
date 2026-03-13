## DAY02循环

1. 分支语句：单分支；双分支；多分支：if else

2. 循环结构 ：while ;for[可迭代对象的遍历]

3. 可迭代对象包括：序列【字符串、列表、元组】、字典、迭代器对象、生成器函数

4. range() 生成序列，迭代器方法：iter() next()

5. 练习：九九乘法表；

   ```python
   print("*******九九乘法表*******")
   for i in range(1,10):
       for j in range(1,i+1):
         print("{0}*{1}={2}" .format(j,i,(i*j)),end="\t")
       print()
   ```

6. 跳出循环：break；continue；

7. 循环代码优化：

   - 减少不必要计算
   - 嵌套循环内部循环往外提
   - 尽量使用局部变量

8. zip() 并行迭代

   - ```python
     print("********测试zip()并行迭代*")
     	names = ("张三","李四","周五","王八")
         ages = (18,19,20)
         jobs = ("程序员","销售","经理","boos")
         for name,age,job in zip(names,ages,jobs):
         	print("{0}--{1}--{2}".format(name,age,job))
     ```

9. 推导式序列

   - 列表推导式

     - {表达式  for item in 可迭代对象}
     - {表达式  for item in 可迭代对象 if 条件判断}

   - 字典推导式

     - {key_expression : value_expression for 表达式 in 可迭代对象}

   - 集合推导式

     - {表达式 for item in 可迭代对象}
     - {表达式 for item in 可迭代对象 if 条件语句}#

   - 生成器推导式；只能运行一次

   - 可以使用next() 访问，或者转为list() tuple()

   - yield() 函数返回的结果就是一个生成器推导式

   - ```python
     print("*****推导式练习*****")
     y = [x*2 for x in range(1,50) if x%5==0]
     print(y)
     cells = [(row,col) for row in range(1,10) for col in range(1,10)]
     print(cells)
     print("**相同的循环写法**")
     y = []
     for x in range(1,50):
         if x%5==0:y.append(x*2)
     print(y)
     print("**字典推导式**"abcdefghi)
     my_text = "i love you ,i love you"
     char_text = {c: my_text.count(c) for c in my_text}
     print(char_text)
     print("**生成器推导式**")
     gnt = (x for x in range(4))
     print(gnt)   			    # 类似于： <generator object <genexpr> at 0x000001E98FA9A190>
     print(tuple(gnt))			# 需要转换为列表或元组
     for x in gnt:	        	#gnt是（生成器）可迭代对象，只能使用一次
         print(x,end = ",")
     print(tuple(gnt))
     
     # 理解类似于ruturn,但是只能调用一次
     def fun():
         print("a")
         yield 1
         print("b")
         yield 2
     res = fun()
     print(res)
     new_res = fun()
     print(new_res)
     ```

10. 

