
# ATM类
from types import BuiltinFunctionType
from packages.file import User
from packages.cardclass import Card
import random

class Controller():
    """ 功能的实现 """
    # 实例化用户对象和卡对象
    res = User()
    card = Card()
 
    # 登录控制
    def login(self):
        """ 输入你的用户名和密码登录，错误三次加入黑名单black.txt """
        # 调用read_user(),read_black(),get_card()等方法获取读取文件，获得user,black,card信息
        self.res.read_user()
        self.res.read_black()
        self.card.get_card()
        # active 用于控制循环
        active = True        
        while active:
            user_name = input("请输入你的用户名: ")
            card_k = self.card.card_name.index(user_name)
            cardid = self.card.cardid_list[card_k]
            card_islock = self.card.card_islock[card_k]
            # 判定用户是否属于黑名单用户和用户是否存在
            if user_name in self.res.user_list and user_name not in self.res.black_list:
                username_k = self.res.user_list.index(user_name)     # 获取对应账户名的下标
                password = self.res.pwd_list[username_k]             # 通过下标获得对应账户的密码
                # count 用于密码次数的判定
                count = 0                               
                while count<3:
                    password1 = input("请输入你的密码: ")
                    if password1 == password: 
                        if card_islock == "False":
                            print("恭喜你登录成功,可以选择相应的功能体验!")
                            active = False
                            
                            r_value = 1
                            name = user_name
                            break
                        else:
                            print('您卡的状态为不可用，请先解卡!')
                            count = 3
                    else:
                        count += 1
                        quit = input(f"密码错误{count}次，错误三次将锁卡,此时您也可以输入'Q'选择退出。")
                        if quit == "Q":
                            active = False
                            break
                        else:
                            pass
                # while 后面else()是当count计数超过3时执行，输出账户锁定信息
                
                else:
                    self.res.write_black(user_name)
                    self.card.islock(cardid,'t')
                    print("账户已经锁定，请先解卡")
                    active =False
                    r_value = 0
                    name = None
                    cardid = None
            elif user_name in self.res.black_list:
                print("你的账户已锁定，请先解卡")
                active = False
                r_value = 0
                name = None
                cardid = None
            else:
                quited = input("请输入正确的用户名,任意键继续输入用户名或者输入Q退出")
                if quited == 'Q':
                    active = False
                else:
                    pass
        return r_value,name,cardid
    # (0)注册
    def register(self):
        """ 输入未注册过的用户名、密码、省份信息(18位)，会产生相应的卡号(6位)，默认余额为10元 """
        self.res.read_user()
        # user_juide 用于控制循环
        # self.res.read_user()
        user_juide = True
        while user_juide:
            name = input("请输入您的用户名: ")
            # 检测用户表user，是否用户已经存在
            if name in self.res.user_list:
                print("用户已经存在，请选择登录")
                user_juide = False
            else:
                passward1 =  input("请输入您的密码: ")
                passward2 = input("请再次输入您的密码: ")
                userid = input("请输入你的身份信息: ")
                if passward1 == passward2 and len(userid) == 18:
                    # try:
                        # 通过随机数分配卡号
                        while True:
                            cardid = random.randint(100000,1000000)
                            if cardid not in self.card.cardid_list:
                                # 调用write_user方法文件写入user文件
                                self.res.write_user(name,passward1,userid)       
                                self.card.write_card(name,cardid)
                                self.card.init_money(cardid)
                                break
                            else:
                                pass
                        print(f"现在您已注册成功，卡号为: {cardid} 余额: 10元")
                        print("您现在可以体验其他功能! ")
                        user_juide = False  
                    # except:
                else:
                    print("抱歉注册失败，请重新注册! ")

    # (1)查询
    def query(self,name):
        """ 查询当前账户的余额 """
        self.card.get_card()
        self.card.get_card_money()
        k = self.card.card_name.index(name)
        money = self.card.card_money[k]
        self.card.money(k,money)
        print(f"当前账户{self.card.cardid_m_list[k]} 的余额为 {self.card.card_money[k]}")

    # (2)取款
    def get_money(self,name):
        """ 输入你的取款金额 """
        self.card.get_card()
        self.card.get_card_money()
        k = self.card.card_name.index(name)
        money = input(f"当前的账户为{self.card.cardid_m_list[k]} 请输入你取款的金额: ")
        self.card.money(k,money,js=1)
        print(f"当前账户{self.card.cardid_m_list[k]} 的余额为 {self.card.card_money[k]}")

    # (3)存款
    def add_money(self,name):
        """ 输入你的存款金额 """
        self.card.get_card()
        self.card.get_card_money()
        k = self.card.card_name.index(name)
        money = input("请输入你存款的金额: ")
        self.card.money(k,money,js=0)
        print(f"当前账户{self.card.cardid_m_list[k]} 的余额为 {self.card.card_money[k]}")

    # (4)转账
    def save_money(self,name,cardids):
        """ 输入转账的账户和金额，在输入密码即可转账 """
        self.card.get_card()
        self.card.get_card_money()
        cardid = input("请输入对方的账户: ")
        money = input("请输入你的转账金额: ")
        pwd = input("请输入你的密码: ")
        k = self.res.user_list.index(name)
        s1 = self.card.cardid_m_list.index(cardids)
        s2 = self.card.cardid_m_list.index(cardid)
        if cardid in self.card.cardid_m_list and pwd == self.res.pwd_list[k]:
            # 自身账户减少money
            transfer = self.card.money(s1,money,js=1)
            print(f'账户{self.card.cardid_m_list[s1]} 余额为: {self.card.card_money[s1]}')
            if transfer == 1:
                # 对应账户增加money
                transfer = self.card.money(s2,money,js=0)
                if transfer == 0:
                    print(f'转账{money}成功! ')
                else:
                    print('转账失败! ')
            else:
                print('转账失败! ')
        else:
            print('您所要转账的用户不存在,钱多的话可以捐给有需要的人')

    # (5)锁卡
    def lock(self):
        """ 输入想要锁定的用户和注册时的身份信息(18位) 会将卡锁住，即卡的状态为True """
        self.card.get_card()
        self.res.read_user()
        black_name = input("请输入你想要被锁定的用户: ")
        userid = input("请输入你的注册时的身份信息: ")
        k = self.card.card_name.index(black_name)
        cardid = self.card.cardid_list[k]
        if black_name in self.res.user_list and userid in self.res.userid_list:
            self.res.write_black(black_name)
            self.card.islock(cardid,'t')
            print("您的卡已经锁住，将无法使用")
        else:
            print("请输入正确的账户信息!")

    # (6)解卡
    def unlock(self):
        """ 输入正确的被锁定的账户和身份信息(18位) """
        self.res.read_user()
        self.res.read_black()
        self.card.get_card()
        black_name = input("请输入你被锁定的用户名: ")
        # 获取用户对应user表中的user_list元素的下标以获得用户信息userid
        black_name_k = self.res.user_list.index(black_name)
        userid = self.res.userid_list[black_name_k]

        if black_name in self.res.black_list:
            userid_name = input("请输入你注册时的身份信息:")
            # 默认self.userid_list()的列表没有重复的身份信息
            if userid_name == userid and len(userid_name) == 18:
                # 删除文件中被锁定的用户
                self.res.delate_black(black_name,self.res.black_list)
                # 将对应的卡的状态改为False
                k = self.card.card_name.index(black_name)
                self.card.islock(self.card.cardid_list[k])
                print("你的账户已经解锁可以正常登录")
            else:
                print('请输入正确的身份信息')
        else:
            print("请输入正确的用户名。")

    # (7)补卡
    def new_card(self):
        """ 删除之前的卡号相关信息,在黑名单的用户也删除,重新添加卡号 """
        self.res.read_user()
        self.res.read_black()
        self.card.get_card()

        user_name = input("请输入你的用户名: ")
        userid = input("请输入你的身份信息: ")

        # 判定用户是否在卡名单,和身份信息是否正确
        if user_name in self.card.card_name and userid in self.res.userid_list:
            # 判定用户是否在黑名单
            if user_name in self.res.black_list:
                self.res.delate_black(user_name)
            else:
                pass
            # 产生个随机卡号，并判定是否已经存在，存在的话，重新生成新的卡号
            while True:
                cardid = random.randint(100000,1000000)
                if cardid not in self.card.cardid_list:
                    user_pwd = input('请输入新卡的密码: ')
                    # 传入参数获取原用户的下表，更新密码
                    self.res.update_pwd(user_pwd,self.res.user_list.index(user_name))
                    k = self.card.card_name.index(user_name)
                    self.card.get_card_money()
                    # self.card.money(k,self.card.card_money[k])
                    # 更新用户卡号
                    self.card.update_card(user_name,cardid,self.card.card_money[k])
                    self.card.islock(cardid,islock='f')
                    break
                else:
                    pass
        else:
            print("请输入正确的身份信息! ")


    # (8)改密
    def change_pwd(self):
        """ 输入用户名，身份信息，新密码 修改密码 """
        self.res.read_user()
        user_name = input("请输入你的用户名: ")
        userid = input("请输入你的身份信息: ")
        s = self.res.user_list.index(user_name)
        if user_name in self.res.user_list and userid == self.res.userid_list[s]:
            pwd1 = input("请输入新的密码: ")
            pwd2 = input("请再次输入新的密码: ")
            if pwd1 == pwd2:
                res = self.res.update_pwd(pwd1,s)
                if res == 1:
                    print("密码更改成功! ")
                else:
                    print("密码修改失败! ")
        else:
            print("两次输入的密码不一致! ")

    # (9)退出
    def save(self):
        """ 退出 """
        return 0
