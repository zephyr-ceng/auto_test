from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import Select

"""********************************************** 本地类 ********************************************** """
from utils.tool.logger_manager import SimpleLogger
try:
    from .wait import WaitUtils,retry_on_exception
except ImportError:
    from wait import WaitUtils,retry_on_exception

# from selenium.webdriver.common.keys import Keys

BY_MAPPING = {
    "id": By.ID,
    "name": By.NAME,
    "xpath": By.XPATH,
    "css": By.CSS_SELECTOR,
    "class_name": By.CLASS_NAME,
    "link_text": By.LINK_TEXT,
    "partial_link_text": By.PARTIAL_LINK_TEXT,
    "tag_name": By.TAG_NAME,
}

class BaseElement:
    """基础元素类"""
    def __init__(self, driver,logger_name):
        self.driver = driver
        self.wait_utils = WaitUtils(driver,logger_name, timeout=10)
        self.logger = SimpleLogger(logger_name)

    def sleep(self,time):
        """ 强制等待 """
        self.wait_utils.sleep(time)

    """********************************************** 元素定位及操作 **********************************************"""
    def get_element(self,locator,timeout=10):
        """ 获取单个元素 
        Args:
            locator: 定位器
        Returns:
            element
            :param locator: 
            :param timeout: 
        """
        return self.wait_utils.wait_for_element_visible(locator, timeout)
    
    def get_elements(self,locator,timeout=10):
        """ 获取多个元素 
        Args:
            locator: 定位器
        Returns:
            elements
        """
        try:
            return self.wait_utils.wait_for_elements(locator,timeout)
        except:
            print("定位出错")
            raise 

    @retry_on_exception(max_retries=2, delay=1, exceptions=(StaleElementReferenceException,))
    def click(self, locator,timeout=10):
        """ 获取多个元素 
        Args:
            locator: 定位器
        """
        element = self.wait_utils.wait_for_element_clickable(locator, timeout)
        element.click()
    
    def right_click(self, locator,timeout=10):
        element = self.get_element(locator,timeout)
        ActionChains(self.driver).context_click(element).perform()
    
    def double_click(self,locator, timeout=10):
        element = self.get_element(locator,timeout)
        ActionChains(self.driver).double_click(element).perform()
    
    @retry_on_exception(max_retries=2, delay=1, exceptions=(StaleElementReferenceException,))
    def input(self, locator,text, timeout=10, clear_first=True):
        """
        输入文本
        
        Args:
            locator: 定位器
            text: 输入的文本
            timeout: 超时时间
            clear_first: 是否先清空
        """
        element = self.wait_utils.wait_for_element_clickable(locator, timeout)
        
        if clear_first:
            element.clear()
        element.send_keys(text)
    
    def send_keys(self, locator,keys, timeout=10):
        """
        发送键盘按键
        
        Args:
            locator: 定位器
            keys: 按键序列
            timeout: 超时时间
        """
        element = self.get_element(locator,timeout)
        element.send_keys(keys)

    def scroll_to_element(self, locator,timeout=10):
        """
        滚动到元素位置
        
        Args:
            locator: 定位器
            timeout: 超时时间
        """
        element = self.get_element(locator,timeout)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def get_text(self,locator,timeout=10):
        """
        获取元素文本
        
        Args:
            locator: 定位器
            timeout: 超时时间
            
        Returns:
            str: 元素文本
        """
        element = self.get_element(locator,timeout)
        return element.text
    
    def count_elements(self,locator,timeout=10):
        """
        统计匹配的元素数量
        
        Args:
            locator: 定位器
            timeout: 超时时间
            
        Returns:
            int: 元素数量
        """
        elements = self.get_elements(locator,timeout)
        count = len(elements)
        self.logger.debug(f"找到 {count} 个匹配 {locator} 的元素")
        return count
    
    def get_attribute(self,locator, attribute, timeout=10):
        """
        获取元素属性
        Args:
            locator: 定位器
            attribute: 属性名
            timeout: 超时时间
            
        Returns:
            str: 属性值
        """
        element = self.get_element(locator,timeout)
        value = element.get_attribute(attribute)
        return value

    def hover(self,locator, timeout=10):
        """
        鼠标悬停
        
        Args:
            timeout: 超时时间
            :param timeout:
            :param locator:
        """
        element = self.get_element(locator,timeout)
        ActionChains(self.driver).move_to_element(element).perform()

    def get_alert(self,timeout):
        """ 弹窗获取 """
        return self.wait_utils.wait_alert_is_present(timeout)

    def is_displayed(self, locator, timeout=10):
        """
        检查元素是否可见

        Args:
            locator: 定位器 (By, value)
            timeout: 超时时间，默认10秒

        Returns:
            bool: 元素是否可见
        """
        try:
            # 使用 WaitUtils 等待元素可见
            element = self.wait_utils.wait_for_element_visible(locator, timeout)
            if element:
                self.logger.info(f"元素 {locator} 可见")
                return True
            else:
                self.logger.warning(f"元素 {locator} 不可见")
                return False
        except Exception as e:
            # 如果等待超时或出现异常，说明元素不可见
            self.logger.warning(f"检查元素可见性时出错: {e}")
            return False

    def is_selected(self, locator, timeout=10):
        """
        检查元素是否被选中（主要用于复选框、单选框）

        Args:
            locator: 定位器 (By, value)
            timeout: 超时时间，默认10秒

        Returns:
            bool: 元素是否被选中
        """
        try:
            # 先等待元素存在
            element = self.wait_utils.wait_for_element(locator, timeout)
            if element:
                is_selected = element.is_selected()
                self.logger.info(f"元素 {locator} 选中状态: {is_selected}")
                return is_selected
            else:
                self.logger.warning(f"元素 {locator} 未找到")
                return False
        except Exception as e:
            self.logger.warning(f"检查元素选中状态时出错: {e}")
            return False


""" ********************************************** 未完成的下拉框 **********************************************"""
class DropDown(BaseElement):
    """下拉框元素"""
    def select_by_text(self, text: str):
        """通过文本选择"""
        select = Select(self.get_element)
        select.select_by_visible_text(text)
        self.logger.info(f"在下拉框 {self.name} 选择: {text}")
    
    def select_by_value(self, value: str):
        """通过值选择"""
        select = Select(self._get_element)
        select.select_by_value(value)
        self.logger.info(f"在下拉框 {self.name} 选择值: {value}")

class ElementFactory:
    """元素工厂类"""
    
    @staticmethod
    def create_element(driver, locator_type, locator_value, name=None):
        """
        创建元素对象
        
        Args:
            driver: WebDriver实例
            locator_type: 定位类型
            locator_value: 定位值
            name: 元素名称
            
        Returns:
            BaseElement: 元素对象
        """
        locator_type = locator_type.upper()
        
        if locator_type == 'ID':
            locator = (By.ID, locator_value)
        elif locator_type == 'NAME':
            locator = (By.NAME, locator_value)
        elif locator_type == 'CLASS_NAME':
            locator = (By.CLASS_NAME, locator_value)
        elif locator_type == 'TAG_NAME':
            locator = (By.TAG_NAME, locator_value)
        elif locator_type == 'LINK_TEXT':
            locator = (By.LINK_TEXT, locator_value)
        elif locator_type == 'PARTIAL_LINK_TEXT':
            locator = (By.PARTIAL_LINK_TEXT, locator_value)
        elif locator_type == 'CSS_SELECTOR':
            locator = (By.CSS_SELECTOR, locator_value)
        elif locator_type == 'XPATH':
            locator = (By.XPATH, locator_value)
        else:
            raise ValueError(f"不支持的定位类型: {locator_type}")
        
        return BaseElement(driver, locator, name)
