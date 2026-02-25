import logging
from logging import handlers

from path_save import SavePath


class GetLogger(object):
    __logger = None

    @classmethod
    def get_logger(cls):
        """ log 日志文件的生成 """
        path = SavePath()  # 实例化path路径
        if cls.__logger is None:  # 如果为空，
            cls.__logger = logging.getLogger()  # 返回日志记录器
            cls.__logger.setLevel(logging.INFO)  # 设置记录级别
            log_path = path.save_path("log", "run.log")

            # 发送到磁盘文件，并按时间分割日志，默认保存三条（貌似无效）
            th = logging.handlers.TimedRotatingFileHandler(filename=log_path, when='midnight', interval=1,
                                                           backupCount=3, encoding='utf-8')

            fmt = "%(asctime)s %(levelname)s [%(name)s] [%(filename)s (%(funcName)s:%(lineno)d] - %(message)s"
            fm = logging.Formatter(fmt)  # 设置文件格式
            th.setFormatter(fm)  # 设置此日志格式的格式化文件
            cls.__logger.addHandler(th)  # 添加到记录器
            return cls.__logger


# 日志的写入测试
# if __name__ == '__main__':
#     log = GetLogger.get_logger()
#     log.info('测试')
#     log.error("error")
