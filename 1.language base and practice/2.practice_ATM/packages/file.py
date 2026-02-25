class User():
    """
        未解决的问题是多次读取文件内容写入列表:
        ['admin ', 'zhangsan ', 'lisi ', '张三',
         'admin ', 'zhangsan ', 'lisi ', '张三', 
         'admin ', 'zhangsan ', 'lisi ', '张三']
        [' 123456 ', ' 1234567 ', ' 123 ', '456789', 
        ' 123456 ', ' 1234567 ', ' 123 ', '456789', 
        ' 123456 ', ' 1234567 ', ' 123 ', '456789']

        解决方案: 由于只有最后一个元素存在换行，最后单独处理用strip()去除
    """
    user_txt = r'ATM\datebases\user.txt'  # user_txt用户文件
    black_txt = r'ATM\datebases\black.txt'  # black_txt 黑名单用户文件
    user_list = []  # 用户列表
    pwd_list = []  # 密码列表
    userid_list = []  # 用户身份列表
    black_list = []  # 黑名单列表

    # 读取用户信息，将用户以列表形式存入user_list 密码存入pwd_list 身份信息存入userid_list
    def read_user(self):
        # 每次调用resd_()时清空列表
        self.user_list = []  # 用户列表
        self.pwd_list = []  # 密码列表
        self.userid_list = []  # 用户身份列表
        r = []  # userid_list的中间转换用值
        with open(self.user_txt, 'a+', encoding='utf-8') as user_object:
            user_object.seek(0)  # 将光标定于文章开头
            user_names = user_object.readlines()  # 按行读取
            # 循环遍历列表names
            for i in user_names:
                # r =i.strip()                     # 去除换行
                # 此时使用strip()函数去除换行符时，会造成一个重复读取的错误
                rlist = i.split(":")  # 按“:”分隔开
                self.user_list.append(rlist[0])  # 存入用户名列表
                self.pwd_list.append(rlist[1])  # 存入密码列表
                r.append(rlist[2])  # 存入用户身份信息\
        # 通过[j.strip() for j in r] 处理每个元素末尾的换行符
        self.userid_list = [j.strip() for j in r]

    # 读取黑名单，将黑名单用户写入 blacklist[] 列表
    def read_black(self):
        """
            文件元素格式以空格分开: afardfga faefwrg 阿尔法
        """
        self.black_list = []  # 清空原来的黑名单列表，避免多次调用
        with open(self.black_txt, 'a+', encoding='utf-8') as blacktxt:
            blacktxt.seek(0)
            black_name = blacktxt.read()
            # 以空格来分隔元素
            self.black_list = black_name.split(" ")

    def write_user(self, user, passward, userid):
        """ 写入用户信息 """
        with open(self.user_txt, 'a+', encoding='utf-8') as w_user_txt:
            w_user_txt.write('\n' + user + ':' + passward + ':' + userid)

    def write_black(self, user):
        """ 写入黑名单 """
        with open(self.black_txt, 'a+', encoding='utf-8') as w_black_txt:
            w_black_txt.write(' ' + user)

    def delate_black(self, black_name):
        """ 删除黑名单 """
        # 文件元素格式以空格分开: afardfga faefwrg 阿尔法
        #     传入的参数为: black_name 解卡的用户/ 要删除的元素
        #                  black_list 黑名单用户列表
        #     通过 'W+' 的方式写入文件，会覆盖掉文件之前的所有内容
        with open(self.black_txt, 'w+', encoding='utf-8') as del_black:
            # 获取要删除元素的下标，删除元素
            k = self.black_list.index(black_name)
            self.black_list.pop(k)
            # 遍历black_list,将元素挨个写入文件
            for i in self.black_list:
                del_black.write(i + ' ')

    def update_pwd(self, pwd, s):
        """ 传入新的密码pwd,对于用户的下标s """
        self.pwd_list[s] = pwd
        with open(self.user_txt, 'w+', encoding='utf-8') as ud_pwd:
            for i, j, k in zip(self.user_list, self.pwd_list, self.userid_list):
                ud_pwd.write(i + ":" + j + ":" + k + '\n')
        return 1
