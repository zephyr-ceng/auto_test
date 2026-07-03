import os
import requests
import urllib.request
import urllib.error
import functools
import time
from selenium.webdriver.support import expected_conditions as EC

"""********************************************** 本地包 **********************************************"""
try:
    from .element import ElementFactory
    from .locator_manager import LocatorManager
    from .element import BaseElement
except ImportError:
    from element import ElementFactory
    from locator_manager import LocatorManager
    from element import BaseElement
from utils.tool.logger_manager import SimpleLogger
from utils.tool.path_manager import SavePath


def element_action_logger(func):
    """统一元素操作装饰器"""

    @functools.wraps(func)
    def wrapper(self, locator=None, *args, **kwargs):
        start_time = time.time()
        try:
            if locator:
                self.logger.info(f"[START] {func.__name__} -> 操作元素: {locator}")
            else:
                self.logger.info(f"[START] {func.__name__}")

            result = func(self, locator, *args, **kwargs)

            if locator:
                self.logger.info(f"[SUCCESS] {func.__name__} -> 元素操作成功: {locator}")
            else:
                self.logger.info(f"[SUCCESS] {func.__name__}")
            return result
        except Exception as e:
            if locator:
                self.logger.error(f"[ERROR] {func.__name__} -> 元素操作失败: {locator}, 异常: {e}")
                # 可选：截图
                self.take_screenshot()
                # self.screenshot(f"error_{func.__name__}")
            else:
                self.logger.error(f"[ERROR] {func.__name__} 异常: {e}")
            raise
        finally:
            end_time = time.time()
            self.logger.info(f"[TIME] {func.__name__} 耗时: {end_time - start_time:.2f}s")

    return wrapper


class BasePage:
    def __init__(self,driver,page_name = None,logger_name='run'):
        folder = SavePath()
        self.driver = driver
        self.element_factory = ElementFactory
        # self.datatime = datetime
        self.base_element = BaseElement(driver,logger_name)
        self.locator_manager = LocatorManager(logger_name)
        self.page_name = page_name or self.__class__.__name__.replace('Page', '').lower() # 元素定位
        self.locators = self.locator_manager.get_page_locators(self.page_name)
        self.screenshot_dir = folder.get_screenshots_path()
        self.logger = SimpleLogger(logger_name)

    def process_locator(self,page_name,element_name):
        return self.locator_manager.get_locator(page_name,element_name)

    """********************************************** 基础功能封装 **********************************************"""
    def preprocess_url(self,url):
        """URL 预处理函数 - 改进版"""
        if not url:
            self.logger.error("URL 为空")
            return None
        # 方法1：使用 requests 库（如果已安装）
        accessible = False
        try:
            response = requests.head(url, timeout=5, allow_redirects=True)
            if response.status_code < 400:
                accessible = True
                self.logger.info(f"✓ 使用 requests 检查通过: {response.status_code}")
        except ImportError:
            self.logger.warning("requests 库未安装，跳过")
        except Exception as e:
            self.logger.warning(f"requests 检查失败: {e}")

        # 方法2：使用 urllib（带重定向处理）
        if not accessible:
            try:
                # 创建请求，允许重定向
                req = urllib.request.Request(
                    url,
                    method="HEAD",  # 使用 HEAD 方法，更轻量
                    headers={
                        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                    },
                )

                # 安装重定向处理器
                opener = urllib.request.build_opener(urllib.request.HTTPRedirectHandler)
                response = opener.open(req, timeout=5)

                if response.status < 400:
                    accessible = True
                    self.logger.info(f"✓ 使用 urllib 检查通过: {response.status}")
                    final_url = response.url
                    if final_url != url:
                        self.logger.info(f"  重定向到: {final_url}")
                        url = final_url  # 使用重定向后的 URL

            except urllib.error.HTTPError as e:
                # HTTP 错误（如 404, 500）也算"可访问"，只是有错误
                if e.code < 500:  # 400-499 是客户端错误，但网站存在
                    accessible = True
                    self.logger.warning(f"⚠ 网站返回 HTTP {e.code}，但可访问")
                    url = e.url if hasattr(e, "url") else url
                else:
                    self.logger.error(f"✗ 服务器错误: {e.code}")

            except Exception as e:
                self.logger.warning(f"urllib 检查异常: {e}")
        if accessible:
            self.logger.info(f"✓ URL 可访问: {url}")
            return url
        else:
            self.logger.warning(f"⚠ 所有检查都失败，但将继续尝试访问: {url}")
            return url  # 仍然返回 URL，让 driver 尝试访问

    def open_url(self,url):
        """ url 访问测试 """
        if not self.driver:
            # print("未建立连接")
            self.logger.warning("未建立连接")
            return
        try:
            # self.preprocess_url(url)
            url = self.preprocess_url(url)
            self.driver.get(url)
            self.logger.info(f"访问: {url}")
            self.logger.info(f"标题: {self.driver.title}")
            # print(f"访问: {url}")
            # print(f"标题: {self.driver.title}")

            # 获取页面信息
            page_source_length = len(self.driver.page_source)
            self.logger.info(f"页面源码长度: {page_source_length} 字符")
            # print(f"页面源码长度: {page_source_length} 字符")

        except Exception as e:
            self.logger.error(f"测试执行出错:{e}")
            print(f"测试执行出错: {e}")

    def take_screenshot(self,name = "screenshot"):
        """ 截图保存 """
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        screenshot_file = f"screenshot_{timestamp}.png"
        screenshot_file = os.path.join(self.screenshot_dir, screenshot_file)
        self.driver.save_screenshot(screenshot_file)
        self.logger.info(f"截图已保存: {screenshot_file}")
        # print(f"截图已保存: {screenshot_file}")


    def sleep(self, delay_time:float):
        self.logger.info(f"强制等待时间{delay_time}")
        self.base_element.sleep(delay_time)

    """********************************************** 元素定位及操作 **********************************************"""

    @element_action_logger
    def find_element(self, locator, timeout=10):
        return self.base_element.get_element(locator, timeout)

    @element_action_logger
    def find_elements(self, locator, timeout=10):
        return self.base_element.get_elements(locator, timeout)

    @element_action_logger
    def click(self, locator, timeout=10):
        self.base_element.click(locator, timeout)

    @element_action_logger
    def double_click(self, locator, timeout=10):
        self.base_element.double_click(locator, timeout)

    @element_action_logger
    def right_click(self, locator, timeout=10):
        self.base_element.right_click(locator, timeout)

    @element_action_logger
    def input_text(self, locator, text, timeout=10):
        self.base_element.input(locator, text, timeout)

    @element_action_logger
    def send_keys(self, locator, keys, timeout=10):
        self.base_element.send_keys(locator, keys, timeout)

    @element_action_logger
    def scroll_to_element(self, locator, timeout=10):
        self.base_element.scroll_to_element(locator, timeout)

    @element_action_logger
    def get_text(self, locator, timeout=10):
        return self.base_element.get_text(locator, timeout)

    @element_action_logger
    def count_element(self, locator, timeout=10):
        return self.base_element.count_elements(locator, timeout)

    @element_action_logger
    def get_attribute(self, locator, attribute, timeout=10):
        return self.base_element.get_attribute(locator, attribute, timeout)

    # 元素检查
    @element_action_logger
    def is_displayed(self, locator, timeout=10):
        return self.base_element.is_displayed(locator, timeout)

    @element_action_logger
    def is_selected(self, locator, timeout=10):
        return self.base_element.is_selected(locator, timeout)

    # 鼠标操作
    @element_action_logger
    def hover(self, locator, timeout=10):
        self.base_element.hover(locator, timeout)

    # 页面操作（没有 locator）
    def get_current_url(self):
        url = self.driver.current_url
        self.logger.info(f"当前URL: {url}")
        return url
    
    def refresh(self):
        """刷新页面"""
        self.driver.refresh()
        self.logger.info("刷新页面")
    
    def back(self):
        """返回上一页"""
        self.driver.back()
        self.logger.info("返回上一页")
    
    def forward(self):
        """前进到下一页"""
        self.driver.forward()
        self.logger.info("前进到下一页")
    
    """********************************************** 弹窗操作 **********************************************"""
    def get_alert_text(self,timeout):
        """ 获取弹窗 """
        text = self.base_element.get_alert(timeout).text
        self.logger.info(f"获取弹窗文本{text}")
        return text
    
    # TODO: 未完成的function
    """********************************************** 未完成的function **********************************************"""
    def get_title(self):
        """
        获取页面标题
        
        Returns:
            str: 页面标题
        """
        title = self.driver.title
        self.logger.debug(f"页面标题: {title}")
        return title
    

    

    def switch_to_frame(self, frame_reference):
        """
        切换到指定frame
        
        Args:
            frame_reference: frame标识
        """
        self.driver.switch_to.frame(frame_reference)
        self.logger.info(f"切换到frame: {frame_reference}")
    
    def switch_to_default_content(self):
        """切换回默认内容"""
        self.driver.switch_to.default_content()
        self.logger.info("切换回默认内容")
    
    def switch_to_window(self, window_handle):
        """
        切换到指定窗口
        
        Args:
            window_handle: 窗口句柄
        """
        self.driver.switch_to.window(window_handle)
        self.logger.info(f"切换到窗口: {window_handle}")
    
    def get_all_windows(self):
        """
        获取所有窗口句柄
        
        Returns:
            list: 窗口句柄列表
        """
        windows = self.driver.window_handles
        self.logger.debug(f"获取到 {len(windows)} 个窗口句柄")
        return windows
    
    def close_current_window(self):
        """关闭当前窗口"""
        self.driver.close()
        self.logger.info("关闭当前窗口")
    
    def accept_alert(self):
        """接受警告框"""
        alert = self.driver.switch_to.alert
        alert.accept()
        self.logger.info("接受警告框")
    
    def dismiss_alert(self):
        """取消警告框"""
        alert = self.driver.switch_to.alert
        alert.dismiss()
        self.logger.info("取消警告框")
    
    def get_alert_text(self):
        """
        获取警告框文本
        
        Returns:
            str: 警告框文本
        """
        alert = self.driver.switch_to.alert
        text = alert.text
        self.logger.debug(f"警告框文本: {text}")
        return text
    
    def execute_script(self, script, *args):
        """
        执行JavaScript脚本
        
        Args:
            script: JavaScript代码
            *args: 参数
            
        Returns:
            脚本执行结果
        """
        result = self.driver.execute_script(script, *args)
        self.logger.debug(f"执行JavaScript脚本: {script}")
        return result
    
    def wait_for_title_contains(self, title, timeout=10):
        """
        等待标题包含指定文本
        
        Args:
            title: 期望的标题文本
            timeout: 超时时间
            
        Returns:
            bool: 是否成功
        """
        try:
            self.wait.wait.until(EC.title_contains(title))
            self.logger.info(f"页面标题包含: {title}")
            return True
        except:
            self.logger.warning(f"等待页面标题包含 '{title}' 超时")
            return False
    
    def wait_for_url_contains(self, url_part, timeout=10):
        """
        等待URL包含指定文本
        
        Args:
            url_part: URL部分文本
            timeout: 超时时间
            
        Returns:
            bool: 是否成功
        """
        try:
            self.wait.wait.until(EC.url_contains(url_part))
            self.logger.info(f"页面URL包含: {url_part}")
            return True
        except:
            self.logger.warning(f"等待页面URL包含 '{url_part}' 超时")
            return False
    
    def create_element(self, locator_type, locator_value, name=None):
        """
        创建元素对象
        
        Args:
            locator_type: 定位类型
            locator_value: 定位值
            name: 元素名称
            
        Returns:
            BaseElement: 元素对象
        """
        return self.element_factory.create_element(
            self.driver, locator_type, locator_value, name
        )





# if __name__ == "__main__":
#     # 配置
#     VM_CONFIG = {"ip": "192.168.58.128", "port": 5555, "retries": 5}  # 你的虚拟机IP
#
#     client = DriverManager(VM_CONFIG["ip"], VM_CONFIG["port"], VM_CONFIG["retries"])  # 实例化DriverManager
#
#     try:
#         if client.connect_with_retry():
#             base_page = BasePage(client.get_driver())  # 获取Driver
#             # 执行多个测试
#             test_urls = ["https://www.baidu.com"]
#
#             for url in test_urls:
#                 base_page.preprocess_url(url)
#                 base_page.open_url(url)
#                 base_page.take_screenshot()
#                 # client.run_test(url)
#                 time.sleep(2)  # 间隔2秒
#     finally:
#         client.close()
