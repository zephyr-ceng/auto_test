### DAY04 模块

1. pickle 模块的函数 （同json模块）

   ```python
   #- 序列化即是为了网络中方便传输，转换成文件格式，如二进制文件，joson等
   #- dump(对象，文件对象)  序列化，把一个数据对象写入文件
   #- load()  反序列化，从文件中读取数据对象
   #- dumps() 序列化，可以把一个python的任意对象序列化；返回二进制数据
   #- loads()  反序列化；返回原来那个python对象
   ```

2. math()  数学模块

   ```ini
   import math
   math.ceil() 	:向上取整
   math.floor() 	:向下取整
   .round() 		:四舍五入
   .pow() 			:x的Y次方
   .sqrt() 		:开平方，返回浮点类型
   .fabs() 		:绝对值，浮点类型
   .modf() 		:将数值拆分为小数和整数，浮点型
   .copysign(a,b) 	:将b符号返回给a,浮点数
   .fsum() 		:将一个容器类的数据进行求和，结果为浮点型
   .factorial() 	:返回一个数的阶乘
   .pi / .e  / .tau
   .inf() 浮点正无穷大
   ```
   
3. random()  随机模块

   ``` python
   import random
   random.random() 	:0-1的随机小数		
   .randrange(start,stop,step) :指定范围内的随机整数
   .randint()  		:指定范围随机产生整数
   .uniform()  		:返回随机小数
   .choice()  			:随机获取序列中的值
   .sample() 			:指定列表或字符取指定数量的样本
   .shuffle()  		:随机打乱列表中的数值
   ```

4. OS 操作系统接口模块

   ```python
   import os
   # .getcwd() 返回当前的工作目录
   # .chedir() 修改当前的工作目录
   # .listdir() 获取当前目录的所有内容，返回列表
   """
   os.walk()
   生成目录树中的文件名，方式是按上->下或下->上顺序浏览目录树。对于以 top 为根的目录树中的每个目录（包括 top 本身），它都会生成一个三元组 (dirpath, dirnames,filenames)。dirpath：表示目录路径的字符串；dirnames:子目录名称组成的列表，filenames:非目录组成的列表
   """
   # .mkdir() 创建文件夹；mkdirs() 递归创建文件
   # .rmdir() 删除空文件夹；.rovemdirs() 递归删除空文件夹（删除最后一个） 
   # .remove() 删除文件
   # .rename() 重命名
   # .system() 执行系统命令
   
   # os.path.abspath() 相对路径转换为绝对路径
   # .path.basename() 返回路径的最后一部分
   # .path.dirname() 返回路径最后一部分之前的
   # .path.join() 拼接路径，.path.split()  拆分路径，.path.splittext() 获取文件后缀名
   # .path.getsize() 获取文件大小
   # .path,isdir() 检测文件夹是否存在
   # .path.isfile() 检测文件是否存在
   # .path.exists() 检测路径或文件是否存在，.path.samefile() 检测两个路径是否指向同一个目标
   import os
   def file_path(name):
       """ 获取当前绝对路径添加文件 """
   	path = os.path.dirname(os.path.abspath(__file__))
   	file_path = 'file:///' + path + name
   # /forms.html 为文件名
   # root 路径；dirs 子目录列表，files 非子目录，topdown disnames修改与否，一般使用False
   for root ,dirs,files in os.walk(cwd,topdown=False):
       for name in files:
           print(name)
           print(os.path.join(root,name))
       for name in dirs:
           print(os.path.join(root,name))
   ```
   
5. shutil 高级文件操作

   ```ini
   import shutil
   shutil.copy() 		:文件拷贝到指定位置
   .copytree() 		:拷贝整个目录和文件结构
   .rmtree() 			:删除整个文件夹
   .move() 			:移动文件和修改文件名
   ```

6. zipfile  压缩模块

   ```python
   import os
   import zipfile
   # .ZipFile() 压缩，类似于open() 方法写入文件
   # .extractall() 解压缩所有文件，可加目录
   # .make_archive(name,压缩格式，压缩文件路径) 归档压缩
   # 压缩当前文件夹下的所有文件
   with zipfile.ZipFile('name','w',zipfile.ZIP_DEFLATED) as myzip:
       # 获取当前目录中的项
       arr = os.listdir('当前路径')
       for i in arr:
           myzip.write(i)
   ```

7. time 模块

   ```ini
   import time
   # time.time() 获取当前系统的时间戳; .ctime() 获取当前时间的时间字符串
   # .localtime() 将时间戳转换为时间元组
   # .asctime() 获取格式化时间，英文下的时间
   # .strftime() 如：time.strftime("%y-%m-%d %H:%M:%s",time.localtime())、（%Y-%m-%d %H:%M:%S %w） %w 周几
   # .struct_time.tm_year() 获取年；.struct_time.tm_mon 获取月份
   # .localtime() 获取当前时间的元组
   # .perf_counter() 开始时间戳
   start = time.perf_counter()
   for i in range(1000000)
   if "acb" > abc:
       pass
   end = time.perf_counter()
   print(end-start)
   
   # 获取当前系统时间，格式化输出
   time.strftime('%Y-%m-%d', time.localtime(time.time))
   
   	import datetime
   	datetime.date() 			 :日期类
   		.today() / 				:.strftime(format)格式化需要的时间 
   		.timple() 				:将日期转换为struct_time，时间元组
   		.formtimestamp() 		:将时间戳转为date对象
   	datetime.time() 			:时间类
   	datetime.datetime() 		:时间日期类
   		.now() 					:返回当前日期时间对象
   		.ctime() 				:返回日期对象
   		.time() 				:返回时间对象
   	datetime.timedelta() 			:时间计算类
   		d1-d2 					:返回两日期间的timedalta对象
   		days() 					:返回两日期之间天数
   		total_seconds() 		 :返回总秒数
   ```
   
8. calendar() 日历模块

   ```python
   import calendar
   """ 
       calendar 日历模块的使用，通过万年历练习;
          calendar.monthrange(year,month)
       返回指定月份的星期数(sunday为第一天)，指定年数的月份的天数
    """
   def ym(y,m):
           res = calendar.monthrange(y,m)
           print(f"******这是{y}年第{m}月*****",end='\n')
           days = res[1]  # 当月的天数
           w = res[0]+1   # 当前月份第一天的星期数
           print(' 一  二  三  四  五  六  日 ')
           d = 1
           while d <=days:
               for i in range(1,8):
                   # 判断是否输出，确定每个月第一天前面的空格(i<w and d==1)
                   # 最后一天的空格后面（d>days），w表示前面空格个数
                   if d > days or (i<w and d==1):
                       print(' '*4,end="")
                   else:
                       print(' {:0>2d}'.format(d),end=" ")
                       d += 1
               # 换行控制
               print()
   a =2020
   b = 2023
   for i in range(a,b):
       for j in range(1,13):
           ym(i,j)
   ```
   
9. sys模块，解释器相关

   ```ini
   	import sys
   	sys.exit() :控制程序退出
   	sys.path() :获取模块搜索路径，是一个目录列表
   	sys.platform() :获取当前系统平台
   	sys.argv() :从程序外部向程序传递参数
   ```
   
10. numpy

11. pandas

12. requests