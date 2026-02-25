from time import sleep

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
import time


driver = webdriver.Chrome()
driver.get("https://passport.ctrip.com/user/reg/home")
driver.find_element_by_css_selector("#agr_pop>div.pop_footer>a.reg_btn.reg_agree").click()
time.sleep(3)
# 以下代码的功能是获取滑块元素
sour = driver.find_element_by_css_selector("#slideCode>div.cpt-drop-box>div.cpt-drop-btn")
print(sour.size['width'])
print(sour.size["height"])
# 以下代码的功能是获取滑块区域元素
ele = driver.find_element_by_css_selector("#slideCode>div.cpt-drop-box>div.cpt-bg-bar")
print(ele.size['width'])
print(ele.size["height"])

# 拖动滑块
ActionChains(driver).drag_and_drop_by_offset(sour, ele.size['width'], sour.size["height"]).perform()
sleep(2)
driver.quit()

