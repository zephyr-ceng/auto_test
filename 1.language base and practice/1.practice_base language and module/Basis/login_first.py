""" 实现注册登录功能 """
login = input("请选择注册or登录: (0注册，1登录)")
user  = 'bilibili_course/fist.txt'
# user_name 用户名
# user_password 密码相关

# file 函数，读取文件内容
def file():
    with open(user,'a+') as names:
        # 使用a+模式读取，将指针位置放于0处
        names.seek(0)
        name = names.read()
        name_list = name.split()
    # names.close()
    return name_list


if int(login) == 0:
    user_name = input("请输入用户名：")
    res = file()
    # 判定用户名是否在文件中
    for i in res:
        if user_name == i:
            print("用户已经注册过，请选择登录！")
            break
   
    else:
            # if [i for i in res if user_name is i]:
            #     print("")   
        user_password1 = input("请输入密码：")
        # 判定用户名与密码是否相同
        if user_name == user_password1 :
            print("用户名与密码相同")
            user_password1 = input("请重新输入密码：")
        user_password2 = input("请再次输入密码：")
        try:
            if user_password1 == user_password2 :
                with open(user,'a') as user_login_object:
                    user_login_object.write(f" {user_name} ")
                    user_login_object.write(user_password2)
                print("恭喜你，注册成功")

        except:
            print("注册失败")
elif int(login)==1:
    # if user_name == None:
    user_name = input("请输入用户名：")
    # active = True
    # while active:
    #     # 判定用户名是否在文件中
    res = file()
    for j in res:
        if user_name == j:
            count = 0
            # 密码判定
            active = True
            while  active == True:
                user_password = input("请输入密码：")
                for k in res:
                    if user_password == k:
                        print("恭喜你登录成功")   
                    active = False
                    continue
                else:
                    count +=1
                    if count >= 3:
                        print("恭喜你锁定账户，你可真是个大傻子")
                        break
            break
    else:
        user_name = input("请重新输入正确的账户名：")
else:
    print("请选择正确的数字")
              
        
