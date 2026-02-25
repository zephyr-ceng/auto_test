# 时间模块
import time
import datetime
from datetime import date


def times():
    """ time 模块 """
    # 时间戳
    print(time.time())  # out: 1646106305.3631895

    today = datetime.date.today()
    # 上个月最后一天
    lastMonthLastDay = datetime.date(today.year, today.month, 1) - datetime.timedelta(1)
    print(lastMonthLastDay)
    # 上个月第一天
    lastMonthFirstDay2 = datetime.date(lastMonthLastDay.year, lastMonthLastDay.month, 1)
    print(lastMonthFirstDay2)


if __name__ == '__main__':
    times()
