## DAY1基础

1. ##### 字符串string

   - print 打印显示；input 获取输入内容；+ 拼接字符串

   - str() 字符串转义；**replace() 实现字符串替换**

   - slice() 字符串切片【起始 : 终止：步长】；

   - split() 分割字符串；join() 合并字符串【"*".join(a)】

     ```python
     # join 链接的使用
     var = {'names':'name','ids':'id','ages':'age'}
     varlist2 = ['='.join((i,var[i])) for i in var]
     ```

     

   - strip() 去除两侧指定字符串，rstrip()，lstrip()

   - 字符串常用方法

     | len() 长度                                                  | 大小写转换                      |
     | :---------------------------------------------------------- | :------------------------------ |
     | startswith() 指定字符串开头                                 | capitalize() 首字母大写         |
     | endswith() 指定字符串结尾                                   | title() 每个单词首字母都大写    |
     | find() 第一次字符串出现的位置 rfand() 最后一次              | upper() 全部大写                |
     | count() 字符串计数 / isalnum() 判断所有字符串全是数字或字母 | lower() 全部小写                |
     | stirp() 去除首尾信息                                        | swapcase() 所有大小写转换       |
     | 导入io 使用stringIＯ()                                      | 字符串格式化 format() : {}代替% |
     | isupper() 检测大写；islower() 检测小写                      |                                 |

2. 运算符优先级

   <img src="img.assets/运算符-16467074936513.png"/>

3. ##### 列表list 

   - 列表元素方法  **[]创建列表**
   
   - 二维列表，存储表格等；占用空间少，浪费内存少，随元素增加而增加
   
     <img src="img.assets/list-164670780434333.png"/>
     
     
   
4. ##### 元组tuple；同列表 **()创建**

   - ​	zip() 将多个列表组合为元组

   - 是不可变的

     <img src="img.assets/tuple-164670780670934.png">

5. ##### 字典——无序可变列表dict**{}创建**；

   - get() 获取键值；del() 删除键值/字典 

   - 添加键值对：[key,value];update [key,value]

     <img src="img.assets/dict-164670781080935.png"/>

     键值不允许重复，键不允许变，可以用数字、字符串、元组、列表；

   - 内存浪费多，查找速度快，不会随着key的增加而变慢

   - 通过for循环遍历字典

   - ```python
     user = {'username':'efermi','first':'emrico','last':'fermi'}
     for key,value in user_.items():
         print("key:" + key)
         print("value:" + value)
     ```

   - ```python
     favorite_languages = {'jen':'python','sarah':'c','edward':'rudy','phil':'python'}
     friends = ['phil','sarah']
     for name in favorite_langages.keys():
         print(name.title())
         if name in friends:
             print(" Hi " + name.title() + ",I see your favorite_langages is" + favorite_langages[name].title() + "!" )
     ```

   - 字典中的键值关联多个值使用列表

   - ```python
     pizza = {'crust':'thik','tippings':['mushrooms','extra cheese']}
     print("You ordered a " + pizza['crust'] + "-crust pizza " + "with the following toppings")
     for toppings in pizza['topping']:
         print('\t' + toppings)
     ```

     

6. ##### 集合Set ()  （）创建

   - 集合Set()是一个无序不重复元素序列，会自动过滤重复元素，可以理解为dict的key值

   - 需要列表作为输入集合，例如：set1 = set([123,456,789])

   - add() 添加元素；update() ;remove() 删除元素 / discard() 移除集合中的元素

   - set可以做数学上的union(并集)、intersection(交集)、difference(差集)

   - 冰冻集合：frozenset() 一个不可修改的集合，主要是为集合的操作提供一个不可改变的对照集合

   - ```python
     set1=set('hello')
     set2=set(['p','y','t','h','o','n'])
     print(set1)
     print(set2)
     
     # 交集 (求两个 set 集合中相同的元素)
     set3=set1 & set2
     print('\n交集 set3:')
     print(set3)
     # 并集 （合并两个 set 集合的元素并去除重复的值）
     set4=set1 | set2
     print('\n并集 set4:')
     print(set4)
     # 差集
     set5=set1 - set2
     set6=set2 - set1
     print('\n差集 set5:')
     print(set5)
     print('\n差集 set6:')
     print( set6)
     
     
     # 去除海量列表里重复元素，用 hash 来解决也行，只不过感觉在性能上不是很高，用 set 解决还是很不错的
     list1 = [111,222,333,444,111,222,333,444,555,666]  
     set7=set(list1)
     print('\n去除列表里重复元素 set7:')
     print(set7)
     ```

     

7. ##### 循环体

   - if else  / if elif else 
   - while  /  while  else
   - for 多用于遍历；range() 生成数列
   - break 跳出循环体；continue跳出本次循环
   - pass 空语句，用作占位语句
   - ASCII码输入输出：chr() 转换为对应字符，ord()转换为ASCII码值
   
9. 拷贝：

   - 浅拷贝：内存中开辟新地址指向旧地址；
   - 深拷贝：重新分配一块内存，创建一个新的对象，并且将原对象中的元素，以递归的方式，通过创建新的子对象拷贝到新对象中
   
9. python 内置函数

   ```ini
   sort() 按字母排序, sorted(cmp,key,reverse=True): 函数对所有可迭代的对象进行排序操作, true 升序，false 降序。
   reversed()	: 反序列输出
   enumerate() : 将可遍历的数据对象组合为索引序列 >>> list(enumerate(a))  -- > [(0, 1), (1, 2), (2, 3), (3, 4)]
   iter() 	: 迭代器创建, next() 返回迭代器的下一个参数
   slice() : 切片
   all()  : 判定是否包含0、FALSE、" "、有的话返回FALSE 		any() 	 判断给定的迭代器是否全部为空的元素0、" "、False
   filter(): 函数用于过滤序列，过滤不符合的数据，返回有符合元素组成的序列。
   help() : 函数用于查看函数或模块用途的详细说明
   dir() : 函数主要是收集对象的信息。
   id() : 函数用于获取对象的内存地址。
   hash() : 用于获取一个对象的哈希值
   type()函数，如果只有一个参数则返回对象的类型
   ```

   

