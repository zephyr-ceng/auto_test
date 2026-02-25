
# cardclass 银行卡类
from os import write

class Card():
    card_txt = r'ATM\datebases\card.txt'
    card_money_txt = r'ATM\datebases\cardmoney.txt'
    card_name = []          # 卡的用户列表
    cardid_list = []        # 卡号列表
    card_pwd = []           # 卡密列表
    card_islock = []        # 卡的状态列表

    cardid_m_list = []       # 卡的余额文件中的卡号
    card_money = []    # 卡的余额

    def get_card(self):
        """ card信息获取: card_name，cardid_list,card_pwd,card_islocak """

        self.card_name = []          # 卡的用户列表
        self.cardid_list = []        # 卡号列表
        # self.card_pwd = []           # 卡密列表
        self.card_islock = []        # 卡的状态列表
        r = []

        with open(self.card_txt,'a+',encoding='utf-8') as cardtxt:
            cardtxt.seek(0)
            card_names = cardtxt.readlines() # 按行读取
            for i in card_names:
                rlist = i.split(":")
                self.card_name.append(rlist[0])
                self.cardid_list.append(rlist[1])
                # self.card_pwd.append(rlist[2])
                r.append(rlist[2])
        self.card_islock = [j.strip() for j in r]

    def get_card_money(self):
        """ 获取卡里钱的余额: cardid 卡号, card_money 卡里余额 """

        # 多次调用时会重复写入，可加一个清空的设置
        self.cardid_m_list = []       # 卡的余额文件中的卡号
        self.card_money= []    # 卡里的余额
        s = []

        with open(self.card_money_txt,'a+',encoding='utf-8') as c_money:
            c_money.seek(0)
            c_money = c_money.readlines()
            for x in c_money:
                cm_list = x.split(':')
                self.cardid_m_list.append(cm_list[0])
                s.append(cm_list[1])
        self.card_money = [y.strip() for y in s]

    def write_card(self,name,cardid,islock=False):
        """ 将信息写入card.txt """

        with open(self.card_txt,'a+',encoding='utf_8') as w_card:
            w_card.write('\n'+ name + ':' + str(cardid) + ':'  + str(islock))

    def init_money(self,cardid,money=10):
        """ card的初始化 """

        with open(self.card_money_txt,'a+',encoding='utf-8') as in_money:
            in_money.write('\n'+ str(cardid) + ':' + str(money))

    def money(self,cardid_k,money,js=2):
        """ 余额控制: 传入卡号和金额，通过选择返回的js来控制金额的变化 """
        # 上涨
        money = int(money)
        if js == 0:
            s = int(self.card_money[cardid_k]) + money
            k = 0
        # 减少
        elif js == 1:
            if money <= int(self.card_money[cardid_k]):
                s = int(self.card_money[cardid_k]) - money
                k = 1
            else:
                s = int(self.card_money[cardid_k])
                print(f"你的钱太少,只有{s},取不出来可以把女朋友抵押在这里,多给你点! ")
                k = None
        else:
            s = int(self.card_money[cardid_k])
            k = None
        self.card_money[cardid_k] = s                 # 将改变后的money 重新赋值
        with open(self.card_money_txt,'w+',encoding='utf-8') as w_money:
            # w_money.write(i + ':' + str(j) for i,j in zip(self.cardid_m_list,self.card_money))
            # 上面等同于以下：
            for i,j in zip(self.cardid_m_list,self.card_money):
                w_money.write(i + ':' + str(j) + '\n')
        return k

    def islock(self,cardid,islock='f'):
        """ 锁卡控制: 传入cardid 卡号， islock 卡的状态"""
        if cardid in self.cardid_list:
            k = self.cardid_list.index(cardid)
            s = self.card_islock[k] # 获得的S格式是str
            if islock == 'f' and s == 'True':
                self.card_islock[k] = "False"
            else:
                self.card_islock[k] = "True"
        else:
            pass

        with open(self.card_txt,'w+',encoding='utf-8') as in_islock:
            for i,j,l in zip(self.card_name,self.cardid_list,self.card_islock):
                in_islock.write(i + ':' + str(j)  + ':' + str(l) + '\n')

    def update_card(self,card_name,cardid,money):
        """ 删除对应的卡号相关信息,重新写入: card_name,cardid_list,card_pwd,card_islock """
        k = self.card_name.index(card_name)
        with open(self.card_txt,'w+',encoding='utf-8') as del_cardid:
            self.card_name[k] = card_name
            self.cardid_list[k] = cardid
            for i,j,l in zip(self.card_name,self.cardid_list,self.card_islock):
                    del_cardid.write(i + ':' + str(j) + ':' + str(l) + '\n')


        with open(self.card_money_txt,'w+',encoding='utf-8') as del_cardid:
            self.cardid_m_list[k] = cardid
            self.card_money[k] = money
            for i,j in zip(self.cardid_m_list,self.card_money):
                    del_cardid.write(str(i) + ':' + str(j)  + '\n')
