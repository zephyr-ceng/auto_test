
# 获取日志信息
import logging.handlers
from path_save import SavePath


class GetLogs:
    __logger = None  # 清空logger

    @classmethod
    def get_logger(cls):
        path = SavePath()
        if cls.__logger is None:  # 如果为空，
            cls.__logger = logging.getLogger()  # 返回日志记录器
            cls.__logger.setLevel(logging.INFO)  # 设置记录级别
            log_path = path.save_path("log", "run.log")
            # 发送到磁盘文件，并按时间分割日志，默认保存三条（貌似无效）
            th = logging.handlers.TimedRotatingFileHandler(filename=log_path, when='midnight', interval=1,
                                                           backupCount=3, encoding='utf-8')

            # Formatter(fmt) 设置日志格式
            fmt = "%(asctime)s %(levelname)s [%(name)s] [%(filename)s (%(funcName)s:%(lineno)d] - %(message)s"
            fm = logging.Formatter(fmt)
            th.setFormatter(fm)  # 设置此日志格式的格式化文件
            cls.__logger.addHandler(th)  # 添加到记录器
            return cls.__logger


# 测试
# if __name__ == '__main__':
#     log = GetLogs.get_logger()
#     log.info('测试')
#     log.error("error")
