import yaml
import json
from selenium.webdriver.common.by import By
from utils.tool.logger_manager import SimpleLogger
from utils.tool.path_manager import SavePath



class LocatorManager:
    """元素定位器管理器"""

    # 定位器类型映射
    BY_MAPPING = {
        'id': By.ID,
        'xpath': By.XPATH,
        'css': By.CSS_SELECTOR,
        'name': By.NAME,
        'class': By.CLASS_NAME,
        'link': By.LINK_TEXT,
        'partial_link': By.PARTIAL_LINK_TEXT,
        'tag': By.TAG_NAME
    }
    def __init__(self,logger_name):
        """ 初始化定位器 """
        folder = SavePath()
        self.locators = {}
        self.locator_dir = folder.get_locator_path()
        # print(f"地址为：{self.locator_dir}")
        # print(f"folder返回地址：{folder.get_yaml_path()}")
        self._load_all_locators() # 私有方法
        self.logger = SimpleLogger(logger_name)

    def _load_all_locators(self):
        """ 加载所有定位器 """
        try:
            if not self.locator_dir:
                self.logger.info(f"目录不存在{self.locator_dir}")
            if not self.locator_dir.exists():
                raise FileNotFoundError(f"定位器目录不存在：{self.locator_dir}")

            if not self.locator_dir.is_dir():
                raise FileNotFoundError(f"{self.locator_dir}不是一个目录")

            # 获取当前目录下的所有yaml、yml文件
            yaml_files = list(self.locator_dir.glob("*.yaml")) + list(self.locator_dir.glob("*.yml"))
            for yaml_file in yaml_files:
                try:
                    self._load_yaml_locators(yaml_file)
                except Exception as e:
                    self.logger.error(f"YAML文件加载失败:{yaml_file.name}{e}")
                    # print(f"YAML文件加载失败:{e}")
            
            # 加载JSON文件
            json_files = list(self.locator_dir.glob("*.json"))
            for json_file in json_files:
                try:
                    self._load_json_locators(json_file)
                except Exception as e:
                    self.logger.info(f"加载JSON文件失败 {json_file.name}: {e}")
                    raise e
        except (FileNotFoundError, NotADirectoryError) as e:
            self.logger.info(f"配置目录错误: {e}")
            raise  e

    def _load_yaml_locators(self, file_path):
        """从YAML文件加载定位器"""
        with open(file_path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
            self._process_locator_data(data, file_path.stem)
    
    def _load_json_locators(self, file_path):
        """从JSON文件加载定位器"""
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            self._process_locator_data(data, file_path.stem)
    
    def _process_locator_data(self, data, file_name):
        """处理定位器数据"""
        # 空数据检查
        if not data:
            return
        # 遍历页面数据
        for page_name, elements in data.items():
            # 初始化页面存储结构
            if page_name not in self.locators:
                self.locators[page_name] = {}
            # 元素遍历
            for element_name, locator_info in elements.items():
                # 转换定位器类型
                by_type = locator_info.get('by', 'xpath').lower()
                if by_type not in self.BY_MAPPING:
                    raise ValueError(f"不支持的定位器类型: {by_type}")
                
                by_value = self.BY_MAPPING[by_type]
                element_value = locator_info.get('value', '')
                
                # 存储为(By.XPATH, 'value')格式
                self.locators[page_name][element_name] = (by_value, element_value)

    def get_locator(self, page_name, element_name):
        """获取定位器"""
        if page_name not in self.locators:
            raise KeyError(f"页面 '{page_name}' 未找到")
        
        if element_name not in self.locators[page_name]:
            self.logger.info(KeyError(f"元素 '{element_name}' 在页面 '{page_name}' 中未找到")) # key 会判定查找到的类型是否能够定位
        return self.locators[page_name][element_name]

    def get_page_locators(self, page_name):
        """获取页面所有定位器"""
        if page_name not in self.locators:
            return {}
        return self.locators[page_name]
    
    def reload(self):
        """重新加载定位器"""
        self.locators.clear()
        self._load_all_locators()



if __name__== "__main__":
    locators = LocatorManager('run').get_locator("baidu_login","search_input")
    print(locators)