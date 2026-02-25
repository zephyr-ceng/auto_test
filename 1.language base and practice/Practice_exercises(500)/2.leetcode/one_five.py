from itertools import permutations
import random
import datetime
import time


def flashback():
    """ flashback 倒叙 第一例：四个数字组成不重复的三位数，打印出来 """
    a = 0  # a表示计输出的数
    for i in range(1, 5):
        for j in range(1, 5):
            for k in range(1, 5):
                if i != j and i != k and j != k:
                    print(i, j, k)
                    a += 1
    print(a)


def take_three_number():
    """ 方法二 itertools的permutations方法
        from itertools import permutations
        permutations : 返回列表中的连续R长度的元素排列
    """
    counts = 0
    for i in permutations([1, 2, 3, 4], 3):
        print(i)  # 测试输出
        counts += 1
    print(counts)


def commission():
    """ 提成计算
     10万及以下: 0.1
     10~20: 0.075
     20~40: 0.05
     40~60:0.03
     60~100: 0.015
     100以上: 0.01
    """
    # cm = int(input('净利润:'))
    cm = random.randint(10000, 2000000)  # 随机产生1万到1千万之间的随机数模拟净利润
    print(cm)
    arr = [1000000, 600000, 400000, 200000, 100000, 0]
    rat = [0.01, 0.015, 0.03, 0.05, 0.075, 0.1]
    r = 0  # 奖金
    for i in range(0, 6):
        # 判定利润m是否大于100万，60万……
        if cm > arr[i]:
            # arr[i]:100万，60万，40万，20万，10万，10万以下
            r += (cm - arr[i]) * rat[i]  # 将各对应的档次分别与对应的提成点计算，直到10万处0.1计算完成
            print(r)
            cm = arr[i]  # 将对应的低一档次的金额赋给m
    print(r)


# 如150万 -- 》 10万*0.1 + 10万0.075 + 20万*0.05 + 20万*0.03 + 40万0.015 + 50万*0.01 = 1万+7.5千+1万+6千+6千+5千 =44500


def evaluation():
    """
    第三例：一个整数，加100是完全平方，加168是完全平方，该数为多少
    假设x为这个数： x+100=m**2 x+100+168=n**2
    """
    for m in range(168):
        for n in range(m):
            if (m + n) * (m - n) == 168:
                x = n ** 2 - 100
                print("符合条件的整数有:", x)


# 第四例：判定今天是今年的第多少天？
def date_judgment():
    t = time.strftime('%Y-%m-%d', time.localtime(time.time()))
    print(t)
    d = datetime.date.today().isoweekday()
    print(d)


if __name__ == '__main__':
    date_judgment()
