import os
import sys
import json
import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler
from datetime import datetime
from utils.path_config import SavePath


class JSONFormatter(logging.Formatter):
    """JSON格式的日志格式化器"""

    def format(self, record):
        """JSON格式化日志记录"""
        log_record = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
            "message": record.getMessage(),
        }

        # 添加异常信息
        if record.exc_info:
            log_record["exception"] = self.formatException(record.exc_info)

        # 添加额外字段
        if hasattr(record, "extra"):
            log_record.update(record.extra)

        return json.dumps(log_record, ensure_ascii=False)



class SimpleLogger:
    """简单日志记录类"""

    def __init__(self, name: str,save_dir="../"):
        folder = SavePath()
        self.log_dir = Path(folder.get_logs_path())
        self.assets_dir = Path(folder.get_assets_path())
        self.screenshots_dir = Path(folder.get_screenshots_path())
        self.name = name

        # 创建logger
        self.logger = logging.getLogger(self.name)
        self.logger.setLevel(logging.INFO)
        self.logger.handlers.clear()  # 清除已有处理器

        if not os.path.exists(self.log_dir):
            folder.create_directories()  # 创建对应配置的文件地址
        # 创建文件处理器
        log_file = os.path.join(self.log_dir, f"{self.name}.log")
        print(f"日志记录地址{log_file}")
        file_handler = RotatingFileHandler(
            filename=log_file,
            maxBytes=10 * 1024 * 1024,
            backupCount=10,
            encoding="utf-8",
        )
        file_formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | [%(name)s] | [%(filename)s:%(funcName)s:%(lineno)d] | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        file_handler.setFormatter(file_formatter)
        self.logger.addHandler(file_handler)

    def debug(self, msg):
        """记录调试信息"""
        self.logger.debug(msg)

    def info(self, msg):
        """记录普通信息"""
        self.logger.info(msg)

    def warning(self, msg):
        """记录警告信息"""
        self.logger.warning(msg)

    def error(self, msg, exc_info=False):
        """记录错误信息"""
        try:
            safe_msg = str(msg) if msg else ""
            if "%" in safe_msg:
                safe_msg = safe_msg.replace("%", "")
            if exc_info:
                self.logger.error(safe_msg, exc_info=sys.exc_info())
            else:
                self.logger.error(safe_msg)
        except Exception as log_error:
            # 如果日志记录失败，使用最基础的输出
            print(f"[LOGGER ERROR] 无法记录错误: {log_error}")
            print(f"[ORIGINAL MSG] 原始消息: {msg}")

    def exception(self, msg):
        """记录异常信息（自动包含堆栈）"""
        self.logger.exception(msg)

    @staticmethod
    def get_logger(self,name="run"):
        """获取指定名称的日志记录器"""
        return SimpleLogger(name)


# 此处直接实例化，变为全局的日志记录，路径需要再总目录下
default_logger = SimpleLogger('run')


def debug(msg):
    """记录调试信息"""
    default_logger.debug(msg)


def info(msg):
    """记录普通信息"""
    default_logger.info(msg)


def warning(msg):
    """记录警告信息"""
    default_logger.warning(msg)


def error(msg, exc_info=False):
    """记录错误信息"""
    default_logger.error(msg, exc_info=exc_info)


def exception(msg):
    """记录异常信息（自动包含堆栈）"""
    default_logger.exception(msg)


def get_logger(name = None):
    """获取指定名称的日志记录器"""
    return SimpleLogger(name)


# 日志测试
# if __name__ == "__main__":
#     debug("这是调试信息")
#     info("这是普通信息")
#     warning("这是警告信息")
#     error("这是错误信息")
#     exception("这是异常信息")
