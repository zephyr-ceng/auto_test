# 基本方法搭建
import json
from selenium.webdriver.support.wait import WebDriverWait
import allure
from tool.get_log import GetLogs


class Base:
    # 初始化操作
    def __init__(self, driver) -> None:
        """ driver 的获取 """
        self.log = GetLogs.get_logger()
        self.log.info("正在初始化driver")
        self.driver = driver

    # 查找元素,隐式等待
    def base_find(self, loc, timeout=30, poll=0.5):
        """ loc: list,元素定位信息   timeout: 超时信息    poll: 查找间隔时间 """
        self.log.info(f'正在查找元素：{loc}')
        return WebDriverWait(self.driver, timeout=timeout, poll_frequency=poll).until(lambda x: x.find_element(*loc))

    # 输入方法,获取元素-清空-输入
    def base_send(self, loc, value):
        """ loc: list,元素定位信息 value: 输入的值 """
        self.log.info(f'正在输入：{value}')
        el = self.base_find(loc)
        el.clear()
        el.send_keys(value)

    # 点击
    def base_click(self, loc):
        """ loc: 元素定位信息 """
        self.log.info(f'正在点击：{loc}')
        self.base_find(loc).click()

    # 获取文本
    def base_get_text(self, loc):
        """ loc: 元素定位信息 """
        self.log.info('正在获取文本')
        return self.base_find(loc).text

    # 获取截图，写入报告
    def base_get_img(self):
        self.log.error('断言错误，正在截图写入报告')
        self.driver.get_screenshot_as_file("../image/img_error.png")
        allure.attach.file("../image/img_error.png", "错误截图", allure.attachment_type.PNG)

    # 跳过图片验证码登录
    def base_cookies(self, cookie):
        """ cookie: 登录后获取的cookie登录信息 """
        self.driver.add_cookie(cookie)
