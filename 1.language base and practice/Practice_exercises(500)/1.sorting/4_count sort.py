# 计数排序：count sort 
def count_sort(arr,max_count=100):
    # max_count表示列表中最大的值,默认为100
    count = [0 for _ in range(max_count+1)]     # 表示产生最大值+1的下标数的列表 
    count = [i for i in range(0,max_count+1)]
    # 即count = ["0":val,"1":val,2,3,…………，max_count,max_count+1]
    # 对元素进行计数，用下标的方式
    for val in arr:
        count[val] +=1
    arr.clear()
    # 获取count中的值与下标，count类似于字典，统计了每个数（下标）的次数
    for ind,val in enumerate(count):
        # val表示值，ind表示下标
        for i in range(val):
            arr.append(ind)

import random
res = [random.randint(0,99) for _ in range(1000)] # 0~5之间生成10个数
print(res)
print("***************")
count_sort(res)
print(res)

