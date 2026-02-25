import calendar

""" 
    calendar 日历模块的使用，通过万年历练习
    返回指定月份的星期数(sunday为第一天)，指定年数的月份的天数
    calendar.monthrange(year,month)
 """


def ym(y, m):
    res = calendar.monthrange(y, m)         # 返回工作日，天数，年，月
    print(f"******这是{y}年第{m}月*****")
    days = res[1]  # 当月的天数
    w = res[0] + 1  # 当前月份第一天的星期数
    print(' 一  二  三  四  五  六  日 ')
    d = 1
    while d <= days:
        for j in range(1, 8):
            # 判断是否输出，确定每个月第一天前面的空格(i<w and d==1)
            # 最后一天的空格后面（d>days），w表示前面空格个数
            if d > days or (j < w and d == 1):
                print(' ' * 4, end="")
            else:
                print(' {:0>2d}'.format(d), end=" ")
                d += 1
        # 换行控制
        print()


a = 2020
b = 2023
for i in range(a, b):
    for j in range(1, 13):
        ym(i, j)
