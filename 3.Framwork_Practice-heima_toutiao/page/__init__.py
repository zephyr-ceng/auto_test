
# 存放定位的数据 Xpath CSS等
from selenium.webdriver.common.by import By

""" 为自媒体模块配置数据 """
# 用户名
mp_username = (By.CSS_SELECTOR, '#app > div > div > form > div:nth-child(2) > div > div > input')

# 验证码
mp_code = (By.CSS_SELECTOR, '#app > div > div > form > div:nth-child(3) > div > div > input')

# 登录按钮
mp_login_btn = (By.CSS_SELECTOR, '#app > div > div > form > div:nth-child(5) > div > button')

# 越过验证码登录
mp_cookie = {'key': 'value'}

# 昵称
mp_nickname = (By.XPATH, "/html/body/div[1]/section/section/header/div/span/span")


""" URL """
url_mp = "http://be-toutiao-web.itheima.net/#/login"
url_mis = "http://be-toutiao-web.itheima.net/#/"


""" 文章发布模块配置数据 """
# 发布文章
ar_publish = (By.XPATH, '//*[@id="app"]/section/aside/ul/li[4]')

# 标题
ar_title = (By.XPATH, '//*[@id="app"]/section/section/main/div/div/div[2]/form/div[1]/div/div[1]/input')

# 内容
ar_contend = (By.XPATH, '//*[@id="app"]/section/section/main/div/div/div[2]/form/div[2]/div/div/div[2]/div[1]')

# 无图按钮
ar_button = (By.XPATH, '//*[@id="app"]/section/section/main/div/div/div[2]/form/div[3]/div/div/label[4]/span[1]/span')

# 选择频道
ar_choose_channel = (By.XPATH, '//*[@id="app"]/section/section/main/div/div/div[2]/form/div[4]/div/div/div')

# 发表按钮
ar_pub_button = (By.XPATH, '//*[@id="app"]/section/section/main/div/div/div[2]/form/div[5]/div/button[1]')