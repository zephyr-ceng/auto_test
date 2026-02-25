import cmath
import random
from itertools import permutations


def sqrt():
    """ 求平方根  """
    s = random.randint(1, 100)
    print(s ** 0.5)


def quadratic_equation():
    """ Quadratic equation 一元二次方程求解
        ax**2 + bx + c = 0  d 为data
    """
    a = random.randint(1, 100)
    b = random.randint(1, 100)
    c = random.randint(1, 100)
    d = b ** 2 - (4 - a * c)
    sol1 = (-b - cmath.sqrt(d)) / (2 * a)
    sol2 = (-b + cmath.sqrt(d)) / (2 * a)
    print('结果为 {0} 和 {1}'.format(sol1, sol2))


def get_area():
    """ 求面积 """
    for a, b, c in permutations([i for i in range(100)], 3):
        # 判定是否能组成三角形
        if a + b > c > a - b or b + c > a > b - c or a + c > b > a - c:
            # 计算半周长
            s = (a + b + c) / 2
            # 计算面积
            area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
            print(f"面积是：{area}")
        break


def change():
    """ 交换两个值 """
    x, y = "a", "b"
    print(x, y)
    x, y = y, x
    print(x, y)


def prime_number():
    """ 质数(素数)判定 一个大于1的自然数，除了1和它本身外，不能被其他自然数（质数）整除（2, 3, 5, 7等），
        换句话说就是该数除了1和它本身以外不再有其他的因数。
    """
    while True:
        try:
            a = random.randint(1, 100)
            if a <= 0:
                print('请输入一个正整数。')
            elif a == 1:
                print('1不是质数也不是合数。')
            elif a == 2:
                print('2是质数。')
            else:
                for i in range(2, a):
                    if a % i == 0:
                        print(f'{a}是合数，{a}={i}×{a // i}')
                        break
                else:
                    print('{0}是质数。'.format(a))
            break
        except ValueError:
            print('请输入一个数。')


def prime_num():
    """ 输出指定范围内的质数 """
    s = random.randint(1, 100)
    print(s)
    for i in range(s):
        for j in range(2, i):
            if i % j == 0:
                print(f"{i}是合数，{i}={j}*{i // j}")
                break
        else:
            print(f'{i}是质数')


def factorial():
    """ 阶乘的获取 """
    num = random.randint(-10, 10)
    if num < 0:
        print("负数没有阶乘")
    elif num == 0:
        print(f"0的阶乘为1")
    else:
        number = 1
        for i in range(1, num + 1):
            number = number * i
        print(f"{num}的阶乘为 {number}")


def multiplication():
    """ 九九乘法表 """
    for i in range(1, 10):
        for j in range(1, i + 1):
            print(f'{j}x{i}={i * j}\t', end=' ')
        print()


def fibonacci():
    """ 斐波那契数列 前两相相加为后一项"""
    num = random.randint(1, 20)  # 获取列数的项数
    # 第一和第二项
    n1, n2 = 0, 1
    count = 2
    # 判断输入的值是否合法
    if num == 1:
        print(f"斐波那契数列：{n1}")
    elif num == 2:
        print("斐波那契数列：{n1},{n2}")
    else:
        while count < num:
            nth = n1 + n2
            print(nth, end=" , ")
            # 更新值
            n1, n2 = n2, nth
            count += 1


def armstrong():
    """ Armstrong 阿姆斯特朗数 如果一个n位正整数等于其各位数字的n次方之和,则称该数为阿姆斯特朗数。 """
    arm = []
    for num in range(1, 1000):
        t = len(str(num))
        if num >= 100:
            number = (num // 100) ** t + ((num % 100) // 10) ** t + (num % 100 % 10) ** t
            if number == num:
                arm.append(number)
        elif num >= 10:
            number = (num // 10) ** t + (num % 10) ** t
            if number == num:
                arm.append(number)
        else:
            number = num ** t
            if number == num:
                arm.append(number)
    print(arm)



if __name__ == '__main__':
    armstrong()
