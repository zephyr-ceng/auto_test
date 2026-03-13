## basis_mudule

1. 文件IO类

   ```apl
   文件读取：with open(file,"r",encoding="utf-8")as f: pass
   读取方式：r,w,a,+
   包含方法：read(), readline(),seek(),write(str),writelines(seq),close()
   # json 文件的读取：
   	- skipkeys=true --> 表示可以包含非dict文件indent=2 -> 美化json格式，ensure_ascii=False 表示其余非ascii码
   	json.loads(), json.dumps(obj,skipkeys=True,indent=2，ensure_ascii=False)
   # 文件压缩 import zipfile
   	-zipfile压缩语句：.ZipFile(), .extractall(), make_archive(name,"zip",path)
       # 压缩
       with zipfile.ZipFile(name,"w",zipfile.ZIP_DEFLATED) as myzip:
       	arr = os.listdir(__file__)
       	for i in arr:
       		myzip.write(i)
   ```
   
2. 时间日期

   ```apl
   包含模块：time,datetime
   # time使用语句：
   	- time: .time, .ctime, mktime(), .localtime(), .strftime(), 					strptime(),sleep()
   	- time.struct_time: tm.year() -> 年  tm.mon() -> 月
   	- time.strftime("%y-%m-%d %H:%M:%s %w",time.localtime()) ->获取当前系统时间 
   # datetime语句：
   	- datetime.date.today: .isoweekday(), .timetuple(), .toordinal()
   	- datetime.datetime.now() --> 当前日期
   	- datetime.datetime.strptime('2020-1-1 12:01', '%Y-%m-%d %H:%M') -> 格式化
   	- datetime.datetime.now().strftime('%Y-%m-%d %H:%M') -> 当前日期格式化
   	
   # timedalta语句：today = datetime.date.today() --> 获取当前日期
   	- 上月最后一天
   	  datetime.date(today.year, today.month, 1) - datetime.timedelta(1) 
   	- 上月第一天
   	  datetime.date(lastMonthLastDay.year, lastMonthLastDay.month, 1)
   	- 一周之前
   		today - datetime.timedelta(7)
   	- 上周天
   		lastSunday = today - datetime.timedelta(days=today.isoweekday())
   	- 上周一
   		lastSunday - datetime.timedelta(days=6)
   	- 8小时后
   		datetime.datetime.now() + datetime.timedelta(hours=8
   闰年判定：import calender
   	calendar.isleap(2020)
   ```
   
3. 数据库

   ```apl
   pymysql 模块
   	- # 账号登录
   	conn = connect(host="localhost", port="3306", user="mysql", password="pymysql", database="pymysql_demo", charset="utf-8")
   	- 游标创建
   	cursor = conn.cursor()
   	- # 执行语句
   	sql = "selct * from pymysql_demo"
   	try:
   		cursor.execute(sql)
   		conn.commit()
   	except Exception as e:
   		print(e)
   	- # 关闭游标,关闭连接
   	cursor.close()
   	conn.close()
   ```

4. 操作系统

   ```apl
   文件管理系统 - import os
   os模块：
   	- # 目录方面
   	os.getcwd(),os.listdir(), os.chedir(),os.walk(), os.mkdir(), os.mkdirs()
   	os.remove(),os.rename(),os.system() --> 执行系统命令
   		# os.walk的使用
   		for root ,dirs,files in os.walk(cwd,topdown=False):
       		for name in files:
           		print(name)
           		print(os.path.join(root,name))
       		for name in dirs:
           		print(os.path.join(root,name))
   	- # os.path路径方面
   	.abspath(), .basename(), .dirname(), .join(), .split()
   	def file_path(name):
   		path = os.path.dirname(os.path.abspath(__file__))
   		file_path = "./" + path + name
   	- # os.path检测方面
   	.getsize(), .isdir(), .isfile(), .exists() --> 检测路径或文件是否存在, 		.samefile() -->检测路径是否执行一个对象
   	- 其他相关模块
   		# shutil : .copy(), .copytree(), .rmtree(), .move()
   		# sys: .exit(), .path() --> 搜索路径, .platfrom() --> 获取平台信息
   		# 		.argv() --> 从程序外部向程序传递参数
   ```
   
5. 日志相关

   ```apl
   日志-logging模块 ----> import logging
   	- #步骤：
       	1、清空logger
       	2、判定是否清空，清空后添加日志记录器，设置记录级别
       	3、设置文件保存位置
       	4、设置文件格式（logging.Formater(fmt)），设置日志文件的保存位置、条数、编码格式
       	5、添加到记录器
       	6、返回日志记录器，使用时 实例化后添加日志级别就够了,如末尾
   ```
   
   ```python
   # 文件路径 SavePath
   """ 文件的路径解决 """
   import os
   
   
   class SavePath(object):
       def save_path(self, level, file_name):
           """ 动态目录的获取，level 兄弟目录或兄弟子目录，name 文件名 """
           dir_path = os.path.dirname(__file__)
           file_path = dir_path + os.sep + level + os.sep + file_name      # os.sep 动态获取斜杠
           return file_path
   
   
   # 测试
   if __name__ == '__main__':
       path = SavePath()
       path.save_path("log", "run.log")
   
   ```
   
   ```Python
   # 日志添加 logger
   import logging
   from logging import handlers
   from path_save import PathSave
   
   
   class GetLogger(object):
       __logger = None
       @classmethod
       def get_logger(cls):
           """ log 日志文件的生成 """
           path = PathSave()  # 实例化path路径
           if cls.__logger is None:  # 如果为空，
               cls.__logger = logging.getLogger()  # 返回日志记录器
               cls.__logger.setLevel(logging.INFO)  # 设置记录级别
               log_path = path.save("log", "run.log")
   
               # 发送到磁盘文件，并按时间分割日志，默认保存三条（貌似无效）
               th = logging.handlers.TimedRotatingFileHandler(filename=log_path, when='midnight', interval=1,
                                                              backupCount=3, encoding='utf-8')
               fmt = "%(asctime)s %(levelname)s [%(name)s] [%(filename)s (%(funcName)s:%(lineno)d] - %(message)s"
               fm = logging.Formatter(fmt)  # 设置文件格式
               th.setFormatter(fm)  # 设置此日志格式的格式化文件
               cls.__logger.addHandler(th)  # 添加到记录器
               return cls.__logger
   
   
   # 日志的写入测试
   if __name__ == '__main__':
       log = GetLogger.get_logger()
       log.info('测试')
       log.error("error")
   
   ```
   
   