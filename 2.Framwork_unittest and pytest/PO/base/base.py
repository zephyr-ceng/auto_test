# 导包
import selenium 
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait 
# base 基本事件（点击、查找、文本获取、截图）实现层，

class Base():
    """ 基本事件封装，点击、查找元素，文本获取、截图 """
    def __init__(self) -> None:
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()       # 最大化
        self.driver.get('https://www.baidu.com')

    # 查找元素
    def base_find_element(self,loc,time=30,poll=0.5):
        """ 使用显示等待 """
        return WebDriverWait(self.driver,
            timeout=time,poll_frequency=poll).until(lambda x:x.find_element(*loc))
    # 元素点击
    def base_click(self,loc):
        self.base_find_element(loc).click()

    # 输入
    def base_input(self,loc,value):
        el = self.base_find_element(loc)
        el.clear()
        el.send_keys(value)

    # 文本获取
    def base_get_text(self,loc):
        return self.base_find_element(loc).text

    # 截图获取
    def base_get_img(self):
        self.driver.get_screenshot_as_file("../img")
    

        


