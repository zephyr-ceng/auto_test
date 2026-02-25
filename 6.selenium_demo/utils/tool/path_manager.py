import os
import configparser
from pathlib import Path

class SavePath:
    """路径配置管理器，用于读取config.ini配置文件"""

    def __init__(self, config_dir=None):
        """初始化路径配置管理器"""
        self.config_dir = Path(config_dir or Path(__file__).parent.parent.parent) # 获取根目录
        self.config_file = self.config_dir.joinpath('config')/ "config.ini"
        print(f"file: {self.config_file}")
        self.config = configparser.ConfigParser()
        self._load_config()

    def _load_config(self):
        """加载配置文件"""
        # config_file = self.config_dir / "config.ini"

        if not self.config_file.exists():
            print(f"配置文件不存在: {self.config_file}")
            # 创建默认配置文件
            self._create_default_config()
            return

        try:
            self.config.read(self.config_file, encoding='utf-8')
            # print(f"配置文件加载成功: {config_file}")
            with open(self.config_file, 'r', encoding='utf-8') as f:
                content = f.read().strip()

                # 检查文件是否为空
            if not content:
                print(f"配置文件为空: {self.config_file}，将创建默认配置")
                self._create_default_config()
                return
        except Exception as e:
            print(f"加载配置文件失败: {e}")
            self._create_default_config()

    def _create_default_config(self):
        """创建默认配置文件"""
        try:
            # 确保目录存在
            self.config_dir.mkdir(parents=True, exist_ok=True)

            # 创建默认配置
            self.config['system'] = {
                # 'assets_path': './logs/assets',
                'logs_path': './logs/log/',
                'screenshots_path': './logs/screenshots/',
                'locator_path': './data/locators/',
                'config_path': './config/',
                'data_path': './data/data/'
            }

            self.config['database'] = {
                'host': 'localhost',
                'port': '3306',
                'username': 'root',
                'password': '123456'
            }

            self.config['webdriver'] = {
                'browser': 'chrome',
                'implicit_wait': '10',
                'page_load_timeout': '30',
                'headless': 'false'
            }
            self.config['selenium'] = {
                'browser' : 'chrome',
                'implicit_wait' : 10,
                'page_load_timeout' : 30,
                'headless' : 'false',
                'chrome_driver_path' : './drivers/chromedriver'
            }
            self.config['environment'] = {
                'ip' : '192.168.58.128',
                'port' : 5555,
                'retry' : 3
            }

            # 文件存在即覆盖写入，不存在即创建并写入
            with open(self.config_file, 'w', encoding='utf-8') as f:
                self.config.write(f)

            # print(f"已创建默认配置文件: {self.config_file}")

        except Exception as e:
            print(f"创建默认配置文件失败: {e}")

    def get(self, section, option, fallback=None):
        """获取配置项的值

        Args:
            section: 配置节名称
            option: 配置项名称
            fallback: 默认值（如果配置不存在）

        Returns:
            str: 配置值或默认值
        """
        try:
            return self.config.get(section, option, fallback=fallback)
        except (configparser.NoSectionError, configparser.NoOptionError) as e:
            print(f"获取配置失败 [{section}] {option}: {e}")
            print(f"请先使用'create_directories'创建相关配置")
            raise e

    def get_path(self, section, option, fallback=None):
        """获取路径配置，并确保路径存在

        Args:
            section: 配置节名称
            option: 配置项名称
            fallback: 默认路径

        Returns:
            Path: 路径对象
        """
        path_str = self.get(section, option, fallback)

        if not path_str:
            return None

        # 转换为Path对象并扩展环境变量
        path_str = os.path.expandvars(path_str)
        path = Path(path_str)

        # 如果是相对路径，转换为相对于配置目录的绝对路径
        if not path.is_absolute():
            path = self.config_dir / path

        return path

    # def get_assets_path(self):
    #     """获取资源文件路径"""
    #     return self.get_path('system', 'assets_path')

    def get_logs_path(self):
        """获取日志文件路径"""
        return self.get_path('system', 'logs_path')

    def get_screenshots_path(self):
        """获取截图文件路径"""
        return self.get_path('system', 'screenshots_path')

    def get_locator_path(self):
        return self.get_path('system','locator_path')

    def get_config_path(self):
        return self.get_path('system', 'config_path')

    def create_directories(self):
        """创建所有必要的目录"""
        directories = [
            # self.get_assets_path(),
            self.get_logs_path(),
            self.get_screenshots_path(),
            self.get_locator_path(),
            self.get_config_path()
        ]

        for directory in directories:
            if directory:
                directory.mkdir(parents=True, exist_ok=True)
                # info(f"目录已创建/确认: {directory}")
                # print(f"目录已创建/确认: {directory}")

    def reload(self):
        """重新加载配置文件"""
        self.config.clear()
        self._load_config()


if __name__ == '__main__':
    path_config = SavePath()
    path_config.create_directories()
    # print(path_config.get_assets_path())
    # print(path_config.get_logs_path())
    # print(path_config.get_screenshots_path())
    # print(path_config.get_locator_path())
    # print(path_config.get_config_path())
