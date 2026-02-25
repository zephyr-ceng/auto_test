import time
from functools import wraps
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.tool.logger_manager import SimpleLogger

class WaitUtils:
    """等待工具类"""
    
    def __init__(self, driver,logger_name, timeout=10, poll_frequency=0.5):
        """
        初始化
        
        Args:
            driver: WebDriver实例
            timeout: 超时时间
            poll_frequency: 轮询频率
        """
        self.driver = driver
        self.timeout = timeout
        self.poll_frequency = poll_frequency
        self.logger = SimpleLogger(logger_name)
        self.wait = WebDriverWait(
            driver, 
            timeout, 
            poll_frequency=poll_frequency
        )
    
    def wait_for_element(self, locator, timeout=None):
        """
        等待元素出现
        
        Args:
            locator: 定位器 (By, value)
            timeout: 超时时间，None则使用默认
            
        Returns:
            WebElement: 找到的元素
        """
        wait = self.wait if timeout is None else WebDriverWait(
            self.driver, timeout, poll_frequency=self.poll_frequency
        )
        
        try:
            return wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            self.logger.error(f"等待元素超时: {locator}")
            raise
    
    def wait_for_element_visible(self, locator, timeout=None):
        """
        等待元素可见
        
        Args:
            locator: 定位器 (By, value)
            timeout: 超时时间
            
        Returns:
            WebElement: 找到的元素
        """
        wait = self.wait if timeout is None else WebDriverWait(
            self.driver, timeout, poll_frequency=self.poll_frequency
        )
        
        try:
            return wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            self.logger.error(f"等待元素可见超时: {locator}")
            raise
    
    def wait_for_element_clickable(self, locator, timeout=None):
        """
        等待元素可点击
        
        Args:
            locator: 定位器 (By, value)
            timeout: 超时时间
            
        Returns:
            WebElement: 找到的元素
        """
        wait = self.wait if timeout is None else WebDriverWait(
            self.driver, timeout, poll_frequency=self.poll_frequency
        )
        
        try:
            return wait.until(EC.element_to_be_clickable(locator))
        except TimeoutException:
            self.logger.error(f"等待元素可点击超时: {locator}")
            raise
    
    def wait_for_text_present(self, locator, text, timeout=None):
        """
        等待元素包含特定文本
        
        Args:
            locator: 定位器 (By, value)
            text: 期望的文本
            timeout: 超时时间
            
        Returns:
            bool: 是否找到文本
        """
        wait = self.wait if timeout is None else WebDriverWait(
            self.driver, timeout, poll_frequency=self.poll_frequency
        )
        
        try:
            return wait.until(EC.text_to_be_present_in_element(locator, text))
        except TimeoutException:
            self.logger.error(f"等待文本出现超时: {text} in {locator}")
            return False
    
    def sleep(self, seconds):
        """
        强制等待
        
        Args:
            seconds: 等待秒数
        """
        time.sleep(seconds)
    
    def wait_for_elements(self,locator,timeout=None):
        """ 等待所有元素出现 """
        wait = self.wait if timeout is None else WebDriverWait(
            self.driver, timeout, poll_frequency=self.poll_frequency
        )

        try:
            return wait.until(EC.presence_of_all_elements_located(locator))
        except TimeoutException:
            self.logger.error(f"等待元素超时{locator}")
            raise
    
    def wait_for_elements_visible(self,locator,timeout):
        """ 
        等待所有元素可见 
        Args:
            locator: 定位器
            timeout: 超时时间
        Returns:
            element: 所有元素
        """
        wait = self.wait if timeout is None else WebDriverWait(
            self.driver, timeout, poll_frequency=self.poll_frequency
        )
        try:
            return wait.until(EC.visibility_of_all_elements_located(locator))
        except TimeoutException as e:
            self.logger.error(f"等待元素可见超时: {locator}")
            raise

    def wait_alert_is_present(self,timeout):
        """ 
        等待弹窗
        Returns:
            alert element
        """
        wait = self.wait if timeout is None else WebDriverWait(
            self.driver, timeout, poll_frequency=self.poll_frequency
        )
        try:
            return wait.until(EC.alert_is_present())
        except TimeoutException as e:
            self.logger.error(f"等待弹窗超时")
            raise


def retry_on_exception(max_retries=3, delay=1, exceptions=(Exception,)):
    """
    重试装饰器
    
    Args:
        max_retries: 最大重试次数
        delay: 重试间隔
        exceptions: 捕获的异常类型
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt < max_retries - 1:
                        print(f"{func.__name__} 第 {attempt + 1} 次失败，{delay}秒后重试: {e}")
                        time.sleep(delay)
                    else:
                        print(f"{func.__name__} 失败，已达到最大重试次数 {max_retries}")
            raise last_exception
        return wrapper
    return decorator