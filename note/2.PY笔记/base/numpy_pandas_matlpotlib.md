## numpy

1. 数组创建

   <img src="../py_note/img.assets/n1-16467075391318.png"/>

   

2. 数组属性获取

   ```ini
   import numpy as np  
   数组创建：
   	np.array()
   	np.zeros()
   	np.ones()
   	np.eye() 			:类似于对角矩阵的数组
   	np.empty() 			:未初始化的数组
   	np.asarray() 		:转换为数组，不是创建，是修改
   	np.linspace(start,stop,num,endpoint=True) 等间隔的数组，endpoint 表示stop为最后一个值
   	
   数组的属性：
       a = np.array()数组创建
       a.shape 	:数组a的行数
       a.size 		:数组a的元素个数
       a.reshape    :数组a的维度
       a = arange(10) 创建0~9的数组
       a.reshape() 	:改变数组的维度，与原数组的元素个数相等
   	
   常用函数：
   	arr = np.array()
       transpose(arr)			  :按照a的行列索引值对数据进行转换
       concentrate(,axis=0) 	   :按照特定的方向轴进行拼接，默认是列，axis按行拼接
       stack(arr,asix) 		   :堆叠数组,arr用于堆叠的数组，asix堆叠的方向
       append(arr,values) 		   :将values追加到arr的最后
       insert(arr,obj,values) 	   :将values插入arr中的obj处
       delete() 				  :返回删除obj处数据的值
       np.vstack(a,b) 				:将a和b合并		
       np.concatenate() 			:多个数组合并，axis = 0/1 行/列
       
   矩阵：
   	np.matlib() :矩阵创建
   	getA() :矩阵转数组
   随机模块random：
   	np.random.rand() 	:范围
   	.randn() 			:正态分布
    	.randint() 
       .random()
       .normal() 			:正态分布
       .uniform() 			:均匀分布
       .poisson() 			:泊松分布
   # np.random.choice(5,3)从np.arange(5)中抽取三个数
   # np.random.permutation([1,2,3,4,5,6]) 返回随机数列Series
   # 数组之间是可以运算的
   ```
   
   pandas 
   
   ```python
   # pandas.Series(data,index=None,Dtype,name=None,copy=False,fastpath=false)
   # 生成Series数据，data可以是数组和字典，index为索引，dtype 数据类型
   # DataFrame 看做Series组成的字典 NaN 缺失值
   ```
   
   ```ini
   import pandas as pd
   	pd.Series(data,index,dtype) data可以是数组和字典，index为索引，dtype数据类型float64
   	pd.Dataframe(np.array,index = time,columns = [a,b,c,d]) 
   	Dataframe() 	:可以看做为Series 组成
           data：		:一组数据(ndarray、series, map, lists, dict 等类型)。
           index：		:索引值，或者可以称为行标签。
           columns：     :列标签，默认为 RangeIndex (0, 1, 2, …, n) 。
           dtype：		:数据类型。
           copy：		:拷贝数据，默认为 False。
   
   CSV文件(纯文本存储表格数据)：
   	df = pd.read_csv(a.csv) 读取a.csv文件，搭配 to_string 返回DataFrame类型
   	df.to_csv()				:将文件保存为csv文件
   	df.head() 读取df前N行   df.tail() 读取后N行
   	df.info() 				:返回df表格的基本信息
   json文件:
   	df = pd.read_json(URL & json_file) 读取json文件，内嵌的数据未展开
   # json 模块
   import json
   json.dumps() 			:将python对象编码为json对象
   dicts = {'a': 'Runoob', 'b': 7}
   以json格式化输出：
   data = json.dumps(dicts, sort_keys=True, indent=4, separators=(',', ': '))
   
   json.loads() 	用于解码json数据。返回python字段的数据类型
   ```
   
   Matplotlib 画图模块
