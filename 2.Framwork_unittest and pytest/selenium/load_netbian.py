# 通过selenium 自动下载netbian(彼岸图网)的壁纸
# 使用send_keys 下载


from time import sleep
import selenium
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains

# 设置prefs{路径，窗口弹出}  -> download.default_directory,profile.default_contend_settings.popups
prefs = {'profile.default_contend_sttings.popups': 0,
         'download.default_directory': r'D:\JPEG'}

option = webdriver.ChromeOptions()
option.add_experimental_option('prefs', prefs)
# 浏览器控制
drive = webdriver.Chrome()
URL = 'https://pic.netbian.com/'
drive.get(URL)
sleep(2)
drive.find_element_by_css_selector('#main > div.slist > ul > li:nth-child(1) > a > span > img').click()

# 切换窗口,暂时没跳过登录
handle = drive.current_window_handle  # 获取当前窗口
handles = drive.window_handles  # 获取所有窗口
# handle: CDwindow-3BBF54511F754C844136AD9F725647AD
# handles: ['CDwindow-3BBF54511F754C844136AD9F725647AD', 'CDwindow-140F564AB88CE1CBFB7F5FF802B6C5F5']

for h in handles:
    if h != handle:
        drive.switch_to_window(h)

sleep(4)

drive.close()
