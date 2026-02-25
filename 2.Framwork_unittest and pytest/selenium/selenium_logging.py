# 导包
import logging.handlers
import logging

class GetLogger():
    logger = None

    @classmethod
    def get_logger(cls):
        if cls.logger is None:
            # 获取 日志器，设置级别
            cls.logger = logging.getLogger()
            cls.logger.setLevel(logging.INFO)

            # 获取处理器-控制台，处理器-文件处理-时间分隔，when：时间类型(D,H,M,S,midnight) 间隔，文件数
            sh = logging.StreamHandler()
            th = logging.handlers.TimedRotatingFileHandler(filename="day08/log/log02.log",
                                                           when="midnight",
                                                           interval=1,
                                                           backupCount=30,
                                                           encoding="utf-8")
            # 设置格式器
            fmt = "%(asctime)s %(levelname)s [%(name)s] [%(filename)s (%(funcName)s:%(lineno)d] - %(message)s"
            fm = logging.Formatter(fmt)
            # 将格式器添加到 处理器 控制台  
            sh.setFormatter(fm)
            # 将格式器添加到 处理器 文件
            th.setFormatter(fm)
            # 将处理器添加到 日志器
            cls.logger.addHandler(sh)
            cls.logger.addHandler(th)
        return cls.logger


if __name__ == '__main__':
    logger = GetLogger().get_logger()
    logger.info("info信息被执行")
    logger.error("error信息被执行")