# 这是个主程序执行的地方
from os import name
from packages.viewclass import Views
from packages.controllerclass import Controller
class Main():
    
    def __init__(self) -> None:
        # 实例化对象
        view = Views()
        # 实例化ATM对象
        obj = Controller()
        
        control = True
        while control:
            num = input("请输入选择的操作(数字\Q): ")
            code = ['1','2','3','4','8','9']
            if num == '0':
                obj.register()                          # 注册
            elif num in code:
                # 登录功能,res,name,cardid分别接收三个返回值
                res,name,cardid = obj.login()
                # res用于1,2,3,4,8,9的功能循环控制
                while res == 1:
                    # 有待优化
                    num = input("请再次输入您所需要选择的功能(非0数字 / 'Q'):")
                    if  num == '1':
                        obj.query(name)                 # 查询余额
                    elif num =="2":
                        obj.get_money(name)             # 取款
                    elif num =='3':     
                        obj.add_money(name)             # 存款
                    elif num == '4':
                        obj.save_money(name,cardid)     # 转账
                    elif num == '8':
                        obj.change_pwd()                # 改密
                    elif num == '9':
                        res = obj.save()                # 保存退出
                    elif num == 'Q':                    # 主动退出1,2,3,4,8,9功能循环
                        res = None
                        control = False
                    else:
                        print("请输入正确的数字")
            elif num == '5':    
                        obj.lock()                      # 锁卡
            elif num == '6':
                    obj.unlock()                        # 解卡
            elif num == '7':
                obj.new_card()                          # 补卡
            elif num == 'Q':                            # 退出
                break
            else:
                print("请输入正确的数字体验相应的功能")
        
Main()