print("*******test******")
num=[]
for i in range(10000,99999):
    sum=0
    for j in range(1,5):
        sum = sum+(i%(10**j))*(i//(10**j))
    if sum==i:
        print("%d "%i,end="")

print("******斐波那契数列*******")
x,y = 0,1
print(x,y)
conunt = 10
while conunt>0:
    z = x+y
    print(f'{z}' ,end=',')
    x,y = y,z
    conunt -=1
# 获取用户输入数据
nterms = int(input("你需要几项？")) 
# 第一和第二项
n1 = 0
n2 = 1
count = 2
# 判断输入的值是否合法
if nterms <= 0:
   print("请输入一个正整数。")
elif nterms == 1:
   print("斐波那契数列：")
   print(n1)
else:
   print("斐波那契数列：")
   print(n1,",",n2,end=" , ")
   while count < nterms:
       nth = n1 + n2
       print(nth,end=" , ")
       # 更新值
       n1 = n2
       n2 = nth
       count += 1

print("*********百钱买百鸡************")
"""
公鸡3元，可买33只
母鸡1元，可买100只
小鸡0.5元，可买200只
"""
# 方案的统计
num = 0
for i in range(1,34):
    for j in range(1,101):
        for k in range(1,201): # k = 100-i-j,公鸡母鸡数量确定，小鸡也就确定了
            if i+j+k == 100 and i*3 + j*1 + k*0.5 ==100.0   :
                print(f"公鸡{i}只，母鸡{j}只，小鸡{k}只,花费{i*3 + j*1 + k*0.5}")
                num +=1
print(num)