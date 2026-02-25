from pages.base_page import BasePage
from functools import wraps
import traceback
from selenium.webdriver.common.keys import Keys
from utils.logger import *


def catch_error(error_callback=None):
    """
    捕获异常的装饰器

    参数:
        error_callback: 错误回调函数，默认为打印错误信息
    """
    def decorator(func):
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            try:
                return func(self, *args, **kwargs)
            except Exception as e:
                error_msg = f"发生错误：{e}"

                # 如果有自定义错误回调函数，则使用它
                if error_callback:
                    error_callback(error_msg)
                else:
                    # 默认错误处理
                    print(f"发生错误：{e}")
                    traceback.print_exc()  # 打印完整堆栈跟踪

                # 可以选择返回一个默认值或重新抛出异常
                # return None  # 或者返回其他默认值

        return wrapper

    return decorator




class Patient(BasePage):
    """ 患者管理页面 """
    def __init__(self, driver):
        super().__init__(driver)
        self.page_name = 'finetool_patient'



    def open_url(self,url):
        self.preprocess_url(url)
        self.open_url(url)
        self.sleep(0.5)
        self.take_screenshot()

    def click_create(self):
        locator = self.process_locator(self.page_name,'create_patient')
        self.click(locator)

    def input_name(self,name):
        locator = self.process_locator(self.page_name,'name')
        self.input_text(locator, name)

    def input_birthday(self,birthday):
        locator = self.process_locator(self.page_name,'birthday')
        self.input_text(locator, birthday)
        self.send_keys(locator,Keys.ENTER)


    def input_gender(self,gender):
        if gender == '男':
            locator =  self.process_locator(self.page_name,'gender_man')
            self.click(locator)

        elif gender == '女':
            locator = self.process_locator(self.page_name,'gender_woman')
            self.click(locator)
        else:
            pass

    def input_phone(self,phone):
        locator = self.process_locator(self.page_name,'phone')
        self.input_text(locator, phone)
        self.sleep(0.5)

    def input_remark(self,remark):
        locator = self.process_locator(self.page_name,'remark')
        self.input_text(locator, remark)
        self.sleep(1)

    def click_confirm(self):
        locator = self.process_locator(self.page_name,'confirm')
        self.click(locator)

    def click_cancel(self):
        locator = self.process_locator(self.page_name,'cancel')
        self.click(locator)

    def find_name_help(self):
        locator = self.process_locator(self.page_name,'name_help')
        return self.get_text(locator)

    def find_birth_help(self):
        locator = self.process_locator(self.page_name,'birth_help')
        return self.get_text(locator)

    def find_gender_help(self):
        locator = self.process_locator(self.page_name,'gender_help')
        return self.get_text(locator)

    def find_telephone_help(self):
        locator = self.process_locator(self.page_name,'telephone_help')
        return self.get_text(locator)

    def find_remark_help(self):
        locator = self.process_locator(self.page_name,'remark_help')
        return self.get_text(locator)

    def get_alert_info(self):
        locator = self.process_locator(self.page_name,'alert_info')
        return self.get_text(locator)

    def back(self):
        self.back()

    def back_to_home(self):
        locator = self.process_locator(self.page_name,'back_to_home')
        self.click(locator)

    def create_patient(self,name,birthday,gender,phone,remark):
        self.input_name(name)
        self.input_gender(gender)
        self.input_phone(phone)
        self.input_remark(remark)
        self.input_birthday(birthday)

    def input_select_name(self,name):
        locator = self.process_locator(self.page_name,'select_patient_name')
        self.input_text(locator,name)

    def input_select_telephone(self,telephone):
        locator = self.process_locator(self.page_name,'select_patient_telephone')
        self.input_text(locator,telephone)

    def input_select_gender(self,gender):
        if gender == '男':
            locator = self.process_locator(self.page_name,'select_patient_gender_man')
            self.click(locator)
        elif gender == '女':
            locator = self.process_locator(self.page_name,'select_patient_gender_woman')
            self.click(locator)
        else:
            locator = self.process_locator(self.page_name,'select_patient_gender')
            self.click(locator)

    def get_table_patient(self):
        locator = self.process_locator(self.page_name,'ant-table-row ant-table-row-level-0')
        return self.find_elements(locator)

    def select_patient(self,name,telephone,gender=''):
        """ 患者查询 """
        locator = self.process_locator(self.page_name,'select_patient_btn')
        self.input_select_name(name)
        self.sleep(0.2)
        self.input_select_telephone(telephone)
        self.sleep(0.2)
        self.input_select_gender(gender)
        self.sleep(0.2)
        self.click(locator)
        return self.get_table_patient()



