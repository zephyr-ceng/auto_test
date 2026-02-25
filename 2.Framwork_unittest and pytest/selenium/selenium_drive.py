# 模拟浏览器操作、鼠标、键盘操作

import time
import selenium
from time import sleep, strftime
from selenium import webdriver  # 浏览器类
from selenium.webdriver import ActionChains  # 鼠标类
from selenium.webdriver.common.keys import Keys  # 键盘类
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import select

# 模拟浏览器操作

drive = webdriver.Chrome()
url = 'https://image.baidu.com/'
drive.get(url)  # 打开网址
sleep(2)
drive.maximize_window()  # 最大化窗口
# drive.set_window_size(400,400)     # 设置窗口大小

sleep(2)
drive.maximize_window()
sleep(2)

# 实例化鼠标点击壁纸

bizhi = drive.find_element_by_xpath('//*[@id="wrapper_head_box"]/div/div/div/div/div[3]/a[1]')
action = ActionChains(drive)
action.double_click(bizhi).perform()  # 执行双击操作
# action.double_click(bizhi)执行后才属于元素才能有perform()

sleep(2)

# 定位英雄联盟处，使用click() 方法进入
temp = drive.find_element_by_xpath('//*[@id="lefter-wapper"]/div/div/div[6]/div[2]/a[1]').click()

sleep(2)

# 键盘操作
# drive.find_element_by_xpath().send_keys(Keys.BACK_SPACE)       # 退格操作


# 前进后退刷新操作
drive.back()  # 后退
sleep(2)
drive.refresh()  # 刷新
sleep(1)
drive.forward()  # 前进
drive.refresh()
sleep(2)
drive.close()  # 关闭当前窗口，quite 关闭所有程序

""" title()获取页面title,current_url() 获取当前页面URL """
# x == drive
WebDriverWait(drive, timeout=30, poll_frequency=0.5, ).until(lambda x: x.find_element_by_id('').send_keys())
# 等待
"""
隐式等待: drive.implicitly_wait(30) 所有元素生效
显示等待: WebDriverWait(drive,timeout=30,poll_frequency=0.5,).until(lambda x:x.find_element_by_id('').send_kes())
"""

drive.switch_to.frame()
