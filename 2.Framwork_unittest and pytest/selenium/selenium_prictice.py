

from asyncore import poll
from this import d
import selenium
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait # 导入显式等待
from selenium.webdriver import ActionChains

# 模拟浏览器
drive = webdriver.Chrome()
URL = 'https://image.baidu.com/'
drive.get(URL)
# WebDriverWait(drive,timeout=30,poll_frequency=0.5).until(lambda x:
drive.maximize_window()     # 最大化


# 鼠标点击壁纸
bizhi = drive.find_element_by_css_selector('#wrapper_head_box > div > div > div > div > div.hotquery > a:nth-child(2)')
action = ActionChains(drive)
action.double_click(bizhi).perform()    # 双击鼠标点击壁纸
# WebDriverWait(timeout=30,poll_frequency=0.5).until(lambda x:x.find_element_by_xpath('//*[@id="wrapper_head_box"]/div/div/div/div/div[3]/a[1]').send_keys())

# 定位英雄联盟处
drive.find_element_by_link_text('英雄联盟').click()


# 前进后退属性操作
drive.back()
drive.refresh()
drive.forward()
drive.refresh()

drive.close()   # 与quit区别：quit是关闭所有浏览器窗口，close是关闭当前聚焦的窗口