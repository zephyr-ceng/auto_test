
# 常用的包名
import time
import selenium
from time import sleep, strftime                            # 时间格式化类
from selenium import webdriver                              # 浏览器类
from selenium.webdriver import ActionChains                 # 鼠标类
from selenium.webdriver.common.keys import Keys             # 键盘类
from selenium.webdriver.support import select               # 下拉框
from selenium.webdriver.support.wait import WebDriverWait   # 显示等待
from selenium.webdriver.support import expected_conditions as EC
# expected_conditions 用于检测的类，在网络驱动测试的中常用的测试，用于检测相关的条件
# 如：title_is 表头是否出现 ,alert_is_present 是否有弹窗

# selenium 基本使用框架
# driver_url = r"D:\Program Files (x86)\anaconda3\edgedriver_win64\msedgedriver.exe"
# executable_path=driver_url
"""
设置浏览器不自动关闭,无效果
option = webdriver.ChromeOptions().add_experimental_option('detach',True)
drive = webdriver.Chrome(options=option) 
"""
drive = webdriver.Chrome()
drive.get(r'https://www.baidu.com/') 
sleep(5)


# drive.close()
