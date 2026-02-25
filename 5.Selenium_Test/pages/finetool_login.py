
from pages.base_page import BasePage
from utils.logger import *
from utils.cookie_manager import CookieManager


class Login(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.page_name = 'finetool_login'

    def open_homepage(self, url):
        try:
            info("finetool首页开始访问")
            self.preprocess_url(url)
            self.open_url(url)
            self.sleep(2)
            # self.take_screenshot()
            return True
        except Exception as e:
            error(e)
            print(e)

    def get_form(self):
        try:
            locator = self.process_locator(self.page_name,'submit')
            if self.find_element(locator):
                return True
        except Exception as e:
            info(f"表单未查询到,发生错误{e}")

    def input_user_name(self,user_name):
        """ 用户名 """
        locator = self.process_locator(self.page_name,'user_name')
        # self.find_element(locator).send_keys(user_name)
        self.input_text(locator,user_name)
    
    def input_password(self,password):
        """ 密码 """
        locator = self.process_locator(self.page_name,'password')
        # self.find_element(locator).send_keys(password)
        self.input_text(locator,password)

    def ensure_user_agreement(self):
        """ 用户协议 """
        # TODO: 默认选中，但是checkbox状态无法确认
        locator = self.process_locator(self.page_name,'user_agreement')
        ele = self.find_element(locator)
        if "ant-checkbox-wrapper-checked" not in (ele.get_attribute("class") or ""):
            self.driver.execute_script("arguments[0].click();", ele)

    def click_submit(self):
        """ 点击登录 """
        locator = self.process_locator(self.page_name,'submit')
        self.click(locator)

    def login(self,url,user_name,password):
        self.open_homepage(url)
        # self.take_screenshot()
        # print(self.get_current_url())
        self.input_user_name(user_name)
        self.input_password(password)
        self.sleep(0.5)
        # self.take_screenshot()
        # self.ensure_user_agreement()
        # self.sleep(0.5)
        # self.take_screenshot()
        self.sleep(1)
        self.click_submit()
        self.sleep(0.5)
        url = self.get_current_url()
        self.driver.get(url)
        # TODO: 获取cookies 中的token
        cookies = self.driver.execute_cdp_cmd('Network.getAllCookies', {})  # selenium 4 获取cookies
        CookieManager.save_cookies(cookies)
        print(cookies)
        return cookies
