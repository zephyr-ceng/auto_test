import page
from PO.base.base import Base

class PageLogin(Base):
    """ 具体事件的封装，登录，输入信息，获取异常(文本) """
    # 点击登录
    def page_login_click_link(self):
        self.base_click(page.login_link)

    # 输入用户名
    def page_input_uaername(self,username):
        self.base_find_element(page.login_username,username)

    # 输入密码
    def page_input_pwd(self,pwd):
        self.base_find_element(page.login_pwd,pwd)

    # 输入验证码
    def page_input_code(self,code):
        self.base_find_element(page.login_verify_code,code)
    
    # 确认登录
    def page_login_isok(self):
        self.base_click(page.login_btn)

    # 获取异常
    def page_get_error(self):
        return self.base_get_text()
    # 截图
    def page_get_img(self):
        self.page_get_img()
    # 登录功能
    def page_login(self,username,pwd,code):
        self.page_login_click()
        self.page_input_uaername(username)
        self.page_input_pwd(pwd)
        self.page_input_code(code)
        self.page_login_isok()
