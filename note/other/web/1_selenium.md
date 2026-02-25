## DAY04_selenium

1. 三剑客：自动化套件驱动浏览器`webdriver`, 录制脚本`ide`, 分布式测试`grid`

2. 本地文件测试

   ```ini
   import os
   path = os.path.dirname(os.path.abspath(__file__))
   file_path = 'file:///' + path + '/forms.html'
   # /forms.html 为文件名
   ```

3. 元素定位

   ```ini
   # selenium_position 元素定位
   # 元素：id,name,class_name,CSS
   #       Xpath,tage_name,	link_text,partial_link_text  链接文本定位
   # Xpath,css 右键copy即可：Xpath,selenctor
   # 传入对应参数即可 
   from time import sleep
   import selenium
   from selenium import webdriver
   url = ''
   driver = webdriver.Chrome()
   driver.get(url) 
   driver.find_element(by.id,'')	# 使用xx元素定位就by.xxx,
   
   CSS定位方式：
   1: id组合属性定位
   driver.find_element_by_css_selector("input#kw")
   2: class组合属性定位
   driver.find_element_by_css_selector("input.s_ipt")
   3: 其他属性组合定位
   driver.find_element_by_css_selector("input[name='wd']")
   4: 仅有属性名，没有值也可以
   driver.find_element_by_css_selector("input[name]")
   5: 两个其他属性组合定位
   driver.find_element_by_css_selector("[name='wd'][autocomplete='off']")
   ```
   
4. 浏览器操作

   <img src="img.assets/se1-164670755350210.png"/>

   

5. 获取元素信息

   <img src="img.assets/se2-164670755788311.png"/>

   

6. 等待

   ```python
   from selenium.webdriver.support.wait import WebDriverWait # 导入显式等待
   # 隐式等待：implicitly_wait() 全局元素，传参时间
   # 显式等待：单个元素
   # WebDriverWait(drive,timeout=30,poll_frequency=0.5).until(lambda x:x.find_element_by_id('').send_kes())
   # tineout总时间，poll_frequency间隔时间，
   ```

7. 等待条件

   <img src="img.assets/se3-164670756055712.png"/>

   

8. 鼠标操作

   <img src="img.assets/se4-164670756289513.png"/>

   

9. 键盘操作

   

   ```python
   """ send_keys(path) 上传文件"""
   def test_keys(self):
       self.driver.get('https://www.baidu.com')
       kw = self.driver.find_element_by_id('kw').send_keys("selenium")
       kw.send_keys(Keys.CONTROL,'a')
       sleep(2)
       kw.send_keys(Keys.CONTROL,'x')
       kw.send_keys(Keys.CONTROL,'v')
   ```

   <img src="img.assets/se5-164670756536214.png"/>

   <img src="img.assets/se5-164670756739815.png"/>

   

10. JavaScript 使用

    <img src="img.assets/se6-164670756974516.png">

    ```python
    # url = https://www.baidu.com
    def test_javascript(self):
        self.driver.execute_script("alert('test')")	
        self.driver.switch_to.alert.accept()
        
    # 获取title值
    def test2(self):
        js = 'return document.title'		# 获取title的值
        title = self.driver.execute_script(js)
        print(title)
        
    # 滚动条滚动
    def test3(self):				
        self.driver.find_element_by('kw').send_keys('selenium')
        self.dirver.find_element_by_id('su').click()
        js = 'windows.scrollTo(0,document.body.scrollHeight)'
        self.driver.execute_script(js)
    ```

10. fram ifram切换

    <img src="img.assets/se7-164670757460217.png"/>
    
    
    
12. 下拉框

    <img src="img.assets/se8-164670757667118.png"/>

    

13. 弹出框

    <img src="img.assets/se9-164670757868319.png">

    

    ```python
    """
    # 弹出框 alect 警告框，confirm确认框，prompt 提示框
    # 先定位点击，后处理
    drive.find_element_by_css_selector('').click()      # 定位alert并点击
    aler = drive.switch_to_alert()                       # switch_to_alert 返回 switvh_to.alert
    aler.accept()
    ale = drive.switch_to.alert                         # 获取弹出框
    ale.accept()    # 确认
    ale.dismiss()   # 取消
    ale.text     # 获取文本
    """
    
    WebDriverWait(self.driver,5).until(EC.alert_is_present())
    alert = self.driver.swith_to.alert
    assert alert.text = expected
    alert.accept()
    ```

13. 截图 

    ```python
    # 截图保存：
    # 1、save
    	
    	st = strtime('%Y_%m_%d %H_%M_%s',localtime(time()))
        file_name = st + '.png'
        path = os.path.abspath("xxxx") + '/' + file_name  		# xxxxx文件保存处的上级目录
        self.driver.get_screenshot_as_file(filepath)
    
    # 2、get
    img_path = r''       # 路径及名称
    drive.get_screenshot_as_file(img_path%time.strftime('%Y_%m_%d %H_%M_%s'))       # 截图并保存到imgpath
    # strftime 将时间转换为字符串
    ```

    

15. 窗口切换，截图保存，验证码cookie跳过登录

    ```python
    """
    # 窗口切换 窗口句柄：handle 窗口的唯一标识
    drive.current_window_handle       # 获取所有handle，返回列表
    drive.window_handles              # 获取当前handles
    drive.switch_to_window('windous_handles')   # 传入handles切换窗口
    
    
    
    # 验证码cookie跳过登录
    drive.get_cookies()     # 获取所有cookie
    URL = ''
    drive.get(URL)
    drive.add_cookie({'name':'BDUSS','value':'cookies'})      # 添加cookie,跳过百度登录
    drive.refresh()     # 必须刷新
    """
    ```

    

14. 附件上传

```python
# 可直接通过send_keys(file_path)	上传 input类型
# 第三方工具AutoIt
# pywinauto 第三方库
```

11. 滑块操作

    ```python
    # 获取滑块元素
    sour=driver.find_element_by_css_selector("#slideCode>div.cpt-drop-box>div.cpt-drop-btn")
    # 获取滑块区域元素
    ele=driver.find_element_by_css_selector("#slideCode>div.cpt-drop-box>div.cpt-bg-bar")
    # 拖曳滑块sour到指定位置 size 获取大小 width: 268,
    ActionChains(driver).drag_and_drop_by_offset(sour,ele.size['width'],sour.size["height"]).perform()
    ```

12. 验证码处理

    ```python
    # 可以使用cookies 跳过登录验证
    # 超级鹰识别输入
    ```

    

13. 日志

    ```python
    import logging
    """
    日志优先级：debug、info(信息级别)、warning、error、critical(严重错误)
    设置级别：logging.basicConfig(level=logging.xxxxx)  日志信息智慧记录大于xxxx的级别
    默认为：logging.warning
    
    logging组成：logger日志器(提供记录日志的入口)、handler处理器、foamatter格式器、filter过滤器
    """
    ```

    logger日志器：

    ```python
    打印日志：logger.debug()    logger.info()    logger.warning()    logger.error()    logger.critical()
    设置最低严重级别：logger.serLevel()
    顾名思义：logger.addHandler()   	logger.addFilter()
    ```

    handler处理器对象：

    ```python
    """
    logging.StreamHandler	将日志消息发送到Steam  如：std.out,std.err,File-like
    logging.FileHandler		发送到磁盘
    logging.handlers.RotatingFileHander 		将日志发送到磁盘，并按日志文件大小切割
    logging.handlers.TimedRotaingFileHandler 	 将日志发送到磁盘按时间切割,其属性 badkupCount的日志数量设置会失效
    logging.handlers.HttpHandler 				将日志以get/post发送给一个Http服务器
    logging.handlers.SMTPHandler 				将日志信息发送到指定的email地址
    """
    ```

    常用方法：

    <img src="img.assets/se10-164670758308220.png">

    