# 桶排序 backet sort 基于计数排序：count_sort
def backet_sort(arr,n=100,max_num=10000):
    buckets = [[] for _ in range(n)]        # 创建桶n个即100个，每个桶里排max_num/n个元素
    for var in arr:
        # 表示把var放入几号桶，最后一个桶的最后一个数为max_num-1，
        # 放入max_num时会越界，所有添加min将其放入最后一个桶
        i = min(var // (max_num // n),n-1)  
        buckets[i].append(var)              # 将var放入桶中
        for j in range(len(buckets[i])-1,0,-1):
            if buckets[i][j] < buckets[i][j-1]:
                buckets[i][j],buckets[i][j-1] = buckets[i][j-1],buckets[i][j]
            else:
                break
    sorted_arr = []
    for buc in buckets:
        sorted_arr.extend(buc)
    return sorted_arr
import random
res = [random.randint(0,100) for i in range(10)]
res.append(100)
print(res)
res = backet_sort(res,n=10,max_num=100)
print(res)

            
