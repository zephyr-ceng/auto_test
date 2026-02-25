## linux selenium driver 环境安装

### chrome driver安装

1. [下载chrome ](https://www.google.com/chrome/?platform=linux)

2. [下载chrome Driver （需要与chrome同版本）](https://googlechromelabs.github.io/chrome-for-testing/)

3. 安装chrome & chrome Driver

   ```
   sudo dpkg -i google-chrome-stable_current_amd64.deb
   unzip chromedriver-linux64_zip
   sudo mv -f chromedriver /usr/local/share/chromedriver
   
   // 软连接
   sudo ln -s /usr/local/share/chromedriver /usr/local/bin/chromedriver
   sudo ln -s /usr/local/share/chromedriver /usr/bin/chromedriver
   ```

   

### 静态IP配置

### Selenium driver环境安装

1. java安装

   ```
   sudo apt install openjdk-11-jre-headless -y
   ```

2. selenium driver 安装

   ```c
   wget https://github.com/SeleniumHQ/selenium/releases/download/selenium-.38.0/selenium-server-4.38.0.jar
   // 或者手动安装 https://github.com/SeleniumHQ/selenium/releases/tag/selenium-4.38.0
   ```

3. 启动selenium driver 服务

   | 运行模式          | 作用         | 适用场景          |
   | :---------------- | :----------- | :---------------- |
   | **`standalone`**  | 单机完整模式 | 本地开发测试      |
   | **`hub`**         | 调度中心模式 | Selenium Grid中枢 |
   | **`node`**        | 节点模式     | Grid工作节点      |
   | **`distributed`** | 分布式模式   | 完整Grid集群      |

   | 主机值                             | 含义         | 谁能访问     |
   | :--------------------------------- | :----------- | :----------- |
   | **`localhost`** 或 **`127.0.0.1`** | 仅本机       | 只有本机程序 |
   | **`0.0.0.0`**                      | 所有网络接口 | 局域网和本机 |
   | **`192.168.1.100`**                | 指定IP       | 特定网络接口 |

   ```
   java -jar selenium-server-4.16.1.jar standalone --port 5555 --host 0.0.0.0
   // 进程检查
   ps aux | grep selenium
   // 端口监听
   sudo netstat -tlnp | grep :5555
   
   // 本机访问
   curl http://localhost:5555/wd/hub/status
   curl http://IP_Addr:5555/wd/hub/status
   ```

   



