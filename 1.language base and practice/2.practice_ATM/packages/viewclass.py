# 视图类
class Views():
    def __init__(self) -> None:

        # 欢迎界面
        print("* "*14,end='\n')
        print("*" + " "*25 + '*',end='\n')
        print("*" + "    welcome to bank！    " + "*",end="\n")
        print("*" + " "*25 + '*',end='\n')
        print("* "*14)

        # 操作界面
        print("* "*15,end='\n')
        print("* " + " "*25 + ' *',end='\n')
        print("*" + "   (0)注册      (1)查询    " + "*",end="\n")
        print("*" + "   (5)锁卡      (2)取款    " + "*",end="\n")
        print("*" + "   (6)解卡      (3)存款    " + "*",end="\n")
        print("*" + "   (7)补卡      (4)转账    " + "*",end="\n")
        print("*" + "   (8)改密      (9)退出    " + "*",end="\n")
        print("* " + " "*25 + ' *',end='\n')
        print("* "*15)