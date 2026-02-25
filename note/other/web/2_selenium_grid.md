## DAY04_selenium_grid

### 依赖环境：java 自动化脚本语言环境（python,selenium）

### grid工作原理

<img src="img.assets/se11-164670758650521.png"/>

### 运行

- **下载jar包：[selenium-release.storage.googleapis.com/index.html](http://selenium-release.storage.googleapis.com/index.html)**
  - **需要下载的是 selenium 对应版本的jar 包，查询版本信息：`pip show selenium`**
- **dos 进入 jar 包目录 启动hub : `java -jar selenium-server-standalone-2.53.1.jar -role hub -maxSession 10`** **-port 4444**
- **`java -jar selenium-server-standalone-2.53.1.jar -role node -port 5555 -hub http://192.168.0.245:4444/grid/register -maxSession 5 -browser browserName=firefox,seleniumProtocol=WebDriver,maxInstances=5 ,platform=WINDOWS,version=45.0.2`**
  - **l -role node：表示启动的是node节点**
  - **l -port 5555：指定node节点端口**
  - **l -hub http://192.168.0.245:4444/grid/register：表示hub机地址**
  - **l -maxSession 5：node节点最大会话请求**
  - **l -browser browserName=firefox,seleniumProtocol=WebDriver,maxInstances=5,platform=WINDOWS,version=45.0.2**
  - **这个就是设置浏览器的参数啦，这个很重要；browserName表示浏览器名字，如chrome、firefox、ie；maxInstances表示最大实例，可以理解为最多可运行的浏览器数，这个值很关键，不能大于前面maxSession的值，否则可能会出错；platform表示操作系统；version表示浏览器版本。**