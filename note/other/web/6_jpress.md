## jpress项目搭建

### 环境	

- ### JDK		[Java Archive Downloads - Java SE 8 (oracle.com)](https://www.oracle.com/java/technologies/javase/javase8-archive-downloads.html)

- ### tomcat(服务器) 	[Apache Tomcat® - Apache Tomcat 10 Software Downloads](https://tomcat.apache.org/download-10.cgi)

- ### MySQL（5.0，8.0）  		[MySQL](https://www.mysql.com/cn/)

- ### jpress  		[JPress官网-欢迎访问JPress官方网站](http://www.jpress.io/)，[JPressProjects (github.com)](https://github.com/JPressProjects/jpress)

- **使用时 复制到`tomcat`的`webapps`** **创建对应的数据库（提供库名，用户名，密码，主机）**

### 需求分析 	测试的功能点

- **用户注册**：https://localhost:8080/jpress/user/register
- **用户登录：https://localhost:8080/jpress/user/login**
- **后台管理员登录：https://localhost:8080/jpress/admin/login**
- **文章分类：https://localhost:8080/jpress/admin/artricle/category**
- **添加文章：https://localhost:8080/jpress/admin/artricle/write**

### 项目用例

<img src="img.assets/j1-164670759753623.png"  />

### 新增模块

<img src="img.assets/j2-164670759947124.png"/>

### 使用方式：

```apl
# 适用于无法定位点击一个元素的时候
elem = self.driver.find_element_by_id("xxx")		# 定位元素
rect = elem.rect		# 获取坐标值，返回的是字典
pyaotogui.click(rect['x']+10,rect['y']+120)		# 点击这个元素
```

### 验证码处理

- **python的第三方模块(不是很复杂的验证码)  `pytesserract` `PIL`**

  ```python
  from PIL import Image
  from pytesseract import 
  
  # 截图
  t = time.time
  img_name = str(t) + '.png'
  self.driver.save_screenshot(img_name)
  # 获取验证码的截图的区间
  ce = self.driver.find_element_by_id('xxx')
  left = ce.location['x']
  top = ce.location['y']
  right = ce.size['width'] + left
  height = ce.size['height'] + top
  dpr = self.driver.execute_script("return windows.devicePixelRatio")
  
  # 截图
  im = Image.open(img_name)
  img = im.crop(left*dpr,top*dpr,right*dpr,height*)		
  t = time.time
  img_name2 = str(t) + '.png'
  img.save(img_name2)
  
  # 打开本地图片
  image = Image.open('图片保存的path')
  str = pytesseract.image_to_sting(image)
  
  ```

  

- **第三方AI图片识别的API** [超级鹰验证码识别(chaojiying.com)](http://www.chaojiying.com/)