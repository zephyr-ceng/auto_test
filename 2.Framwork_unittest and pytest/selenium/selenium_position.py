# selenium_position 元素定位
# 元素：id,name,class_name,
#       Xpath,csstage_name,link_text,partial_link_text,

from time import sleep
import selenium
from selenium import webdriver
""" send_keys(path) 上传文件"""
url = ''
driver = webdriver.Chrome()
driver.get(url) 

# id 定位
driver.find_element_by_id(id_='id_name').send_keys('user_name')    # 传入id_name定位id,输入username
driver.find_element_by_id(id_='id_password').send_keys('password')    # 传入id_password定位id，输入password

# name定位 name and class name
driver.find_element_by_name(name='user_name').send_keys('')
driver.find_element_by_class_name(name='password').send_keys('')

# tag_name定位 标签定位
driver.find_element_by_tag_name(name='tage_name').send_keys('')

# link相关定位 文本定位
driver.find_element_by_link_text('link_text').send_keys('')  # 传入link_text定位
driver.find_element_by_partial_link_text('link_text').send_keys('') 

# Xpath定位，绝对路径，右键copy Xpath 结合其他定位使用
driver.find_element_by_xpath('Xpath').send_keys()       # 传入Xpath定位

# CSS定位,标签+属性,右键copy- selenctor
driver.find_element_by_css_selector('CSS_selenctor').send_keys('')  # 传入CSS_selenctor定位
sleep(5)