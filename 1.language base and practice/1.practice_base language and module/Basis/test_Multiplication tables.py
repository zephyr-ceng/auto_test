print("***for循环练习***")
print("***九九乘法表***")
# for x in range(1,10):
#   for y in range(1,x+1):
#     print('%s*%s=%s' %(x,y,x*y),end = '\t')
#       print('{0}*{1}={2}' .format(x,y,(x*y)),end = '\t')
#   print()

print("****倒叙九九乘法表****")
for i in range(9, 0, -1):
    for j in range(9, i - 1, -1):
        print('%s*%s=%s' % (i, j, i * j), end='\t')
    print()

print("***while循环写倒叙乘法表****")
i = 9
while 9 >= i:
    j = i

    while 9 >= j > 0:
        print('{}*{}={}'.format(i, j, i * j), end=" \t")
        j -= 1
    i -= 1
    if i >= 0:
        print("\n")
    else:
        break
        # print("******if/else and for*****")
        # salarySum = 0
        # salary = []
        # for i in range(4):
        #     s = input("请输入一共四名员工的工资（按Q或q结束）")
        #     if s.upper() == "q" or s.upper() == "Q":
        #         print("录入完成，退出")
        #         break
        #     if float(s)<0:
        #         continue
        #     salary.append(float(s))
        #     salarySum +=float(s)
        # else:
        #     print("您全部录入所有员工的薪资")
        # print("录入工资：",salary)
        # print("平均工资{0}".format(salarySum/4))

        # print("******统计100以内的偶数相加*******")
        # for i in range(0,101,2):
        #     sum = i
        #     sum = sum + sum

        # print(sum)
        # for j in range(0,101,1):
        #     sum2 = j
        #     sum2 = sum + sum
        #     if (j%2==1):
        #         sum3 = j
        #         sum3 = sum3 + sum3
        #     else:
        #         sum4 = j
        #         sum4 = sum4 + sum4
        # print(sum2)
        # print(sum3)
        # print(sum4)
