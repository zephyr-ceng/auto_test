## DAY03 File

1. 异常
   
   ```python
   try:
       pass
   # 发生异常的处理
   except:
       pass
   # 无论发生什么都执行
   finally:
       pass
   ```
   
   
   
1. 文件相关操作
   
   <img src="img.assets/file-16467075042934.png"/>
   
   
   
   - ```python
     with open('路径','打开方式w/r/x/a + ',encoding = 'utf-8') as f：
     	f.*
     ```
   
     <img src="img.assets/file2-16467075060295.png"/>
   
     
   
2. 注册登录练习

   ```python
   from typing import Counter, Mapping
   """ 
       userlist[] 用户列表  pwdlist[] 密码列表 blacklist[] 黑名单列表
       user
   
    """
   
   userlist = []
   pwdlist = []
   blacklist = []
   user_txt  = 'bilibili_course/fist.txt'
   black_txt = 'bilibili_course/black.txt'
   # 读取用户信息，将用户以列表形式存入userlist 密码存入pwdlist
   def user():
       # userlist 用户名列表，pwdlist 密码列表，balcklist 黑名单
       with open(user_txt,'a+',encoding='utf-8') as user_object:
           user_object.seek(0)             # 将光标定于文章开头
           names = user_object.readlines() # 按行读取
           # 循环遍历列表names
           for i in names:
               r =i.strip()                # 去除换行
               rlist = r.split(":")        # 按“:”分隔开
               userlist.append(rlist[0])   # 存入用户名列表
               pwdlist.append(rlist[1])    # 存如密码列表
           user_object.close()             # 关闭打开的文件
   # 读取黑名单，将黑名单用户写入 blacklist[] 列表 
   def black():
       with open(black_txt,'a+',encoding='utf-8') as blacktxt:
           blacktxt.seek(0)
           black_name = blacktxt.readlines()
           for j in black_name:
               s = j.strip()
               blacklist.append(s)
           blacktxt.close()
   
   
   # 封装注册功能
   def login():
       active = True
       while active:
           # 判定列表里是否用户已经存在
           username = input("请输入你的用户名：")
           # 检测用户是否属于黑名单
           if username in blacklist:
               print("你已经是黑名单成员，请联系管理员！")
               break
           elif username in userlist:
               print("用户名已经注册过，请选择登录页面")
               active = False
          
           else:
               while True:
                   pwd1 = input("请输入你的密码：")
                   pwd2 = input("请再次输入你的密码：")
                   if pwd1 == pwd2:
                       with open(user_txt,'a+',encoding='utf-8') as object:
                           object.write(f"{username}:{pwd1}\n")
                           object.close()
                           print("恭喜你，注册成功")
                           active = False
                           break
                   else:
                       rs = input("选择i/q 重新输入用户名 / 退出 或者任意键后重新输入密码")
                       if rs is 'i':
                           break
                       elif rs is "q":
                           active = False
                           break
                       else:
                           print("请重新输入相同的密码")
   
   # 封装登录功能
   def logins():
       juide = True        # 控制外层循环
       count = 0           # 控制密码次数的计数
       while juide:
           username = input("请输入你的用户名：")
            # 判定是否是黑名单人员
           if username in blacklist:
               print("你已经是黑名单成员，请联系管理员！")
               break
           elif  username in userlist:
                   inx = userlist.index(username)
                   pwd = pwdlist[inx]
                   while True:
                       passwords = input("请输入你的密码：")
                       if passwords == pwd:
                           print("恭喜你，登录成功！")
                           juide = False
                           break
                       else:
                           print("密码错误")
                           count +=1
                           if count >= 3:
                               print("恭喜你锁定了账户")
                               with open(black_txt,'a+',encoding='utf-8') as black_object:
                                   black_object.write(f"{username}\n")
                                   black_object.close()
                                   juide =False
                                   break
                           rs = input("选择i重新输入用户名/q退出 / 任意键重新输入密码: ")
                           if rs is 'i':
                               break
                           elif rs is "q":
                               juide = False
                               break
                           else:
                               continue
           else:
               print("请输入正确的用户名，或者选择注册")
               break
   
                           
   # 判断是否作为主进程脚本执行
   if __name__ == '__main__':
       
       """ 作为python解释器执行，作为模块导入，不会执行，适合一些脚本测试"""
       # 运行试验
       while True:
           vars =  """ 
           **************************
           ****登录(0)  注册(1) *****
           **************************
           """
           print(vars)
           user()
           black()
           num = input("请输入对应的序号体验功能:")
           if num == "0":
               logins()
           elif num == "1":
               login()
           else:
               print("其余功能还有待开发")
   
   
       ### 未解决函数多次调用的问题
       """ 
       请输入对应的序号体验功能0
       ['souny', 'sam', 'souny', 'sam']
       ['789', '879', '789', '879']
       ['admin', 'zhangshan', 'admin', 'zhangshan']
       请输入你的用户名：
       PS D:\Project\VScode_Python_Project> """
   ```

   