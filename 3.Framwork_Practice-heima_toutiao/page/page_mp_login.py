
# 登录模块事件
from time import sleep
import page
from base.base import Base


class PageMpLogin(Base):

    # 输入用户名
    def page_input_username(self, username):
        self.base_send(page.mp_username, username)

    # 输入验证码
    def page_input_code(self, code):
        self.base_send(page.mp_code, code)

    # 点击登录
    def page_login_click(self):
        self.base_click(page.mp_login_btn)

    # 获取昵称
    def page_get_name(self):
        return self.base_get_text(page.mp_nickname)

    # 组合登录业务
    def page_login(self, name, code):
        self.page_input_username(name)
        self.page_input_code(code)
        sleep(2)
        self.page_login_click()
        sleep(5)
