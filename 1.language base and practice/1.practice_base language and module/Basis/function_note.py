print("*******输入数字实现阶乘**********")

def functions(a):
    z = 1
    if a < 0 :
        print("抱歉请重新输入：")
    elif a == 0:
        print("阶乘为 1 ")
    else:
        print(a)
        for i in range(1,a+1):
            z = z*i
        print(z)
number = int(input("请输入数字："))
functions(number)

k = 1
while number > 1:
    k = k*number
    number -=1
print(k)
print("******递归函数实现阶乘********")
def func(j):
    if j==1:
        return 1
    else:
        return j*func(j-1)
number = int(input("请输入数字："))
res = func(number)
print(res)
print("************数组元素之和**************")
def sum(arr):
    res = len(arr)-1
    # 基线条件
    if len(arr) == 0:
        return 0
    else:
        
        return arr[res] + sum(arr[0:res])
res = [11, 5, 17, 18, 23]
total = sum(res)
print("列表元素之和为: ", total)