## basic

1. 数据类型

   ```apl
   字符串（string），列表(list), 字典（dict）, 元组(tuple),集合(set，不允许重复)
   常用的方法：join(), split(),strip(), append(),extpop(), reverse(), sort(),
   		   dict.values() --> 返回值, dict.items() --> 返回键值
   深拷贝与浅拷贝：
   	- 浅拷贝：内存中开辟新地址指向旧地址；
   	- 深拷贝：重新分配一块内存，创建一个新的对象，并且将原对象中的元素，以递归的方式，通过创建新的子对象拷贝到新对象中
   可迭代对象，迭代器，生成器
   	- 可迭代对象：包含 iter() 方法
   	- 迭代器：可迭代对象包含 next() 方法
   	- 生成器：一个特殊的迭代器
   ```
   
2. 内置函数

   ```ini
   range(), xrange(),yield()
   
   sort() 按字母排序, sorted(cmp,key,reverse=True): 函数对所有可迭代的对象进行排序操作, true 升序，false 降序。
   reversed()	: 反序列输出
   enumerate() : 将可遍历的数据对象组合为索引序列 >>> list(enumerate(a))  -- > [(0, 1), (1, 2), (2, 3), (3, 4)]
   iter() 	: 迭代器创建, next() 返回迭代器的下一个参数
   slice() : 切片
   all()  : 判定是否包含0、FALSE、" "、有的话返回FALSE 		any() 	 判断给定的迭代器是否全部为空的元素0、" "、False
   help() : 函数用于查看函数或模块用途的详细说明
   dir() : 函数主要是收集对象的信息。
   id() : 函数用于获取对象的内存地址。
   hash() : 用于获取一个对象的哈希值
   type() : 函数，如果只有一个参数则返回对象的类型
   zip() : 并行迭代
   
   lamda(), map(), reduce(),filter() -- > 过滤序列
   ```
   
3. 待续