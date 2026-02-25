# 基数排序：Radix sort
def radix_sort(arr):
    # 获取最大值
    max_num = max(arr)
    it = 0
    # 判定数的位数
    while 10 **it <= max_num:
        backets = [[] for _ in range(10)]       # 创建桶
        # 将数按个位十位百位……分入各个桶中
        for var in arr:
            k = (var//(10**it))%10
            backets[k].append(var)
        arr.clear() 
        # 遍历各个桶，输出数据
        for buc in backets:
            arr.extend(buc)   
        # 下一个位数
        it +=1

import random
res = [i for i in range(1000)]
random.shuffle(res)
radix_sort(res)
print(res)