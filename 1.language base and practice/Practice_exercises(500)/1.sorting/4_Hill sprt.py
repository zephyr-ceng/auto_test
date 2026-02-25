# 希尔排序：Hill sorting
def hill_sort_insert(arr,gap):
    # i 表示总列表的元素下标
    for i in range(gap,len(arr)):       # 表示需要比较的数
        tmp = arr[i]
        j = i - gap                     # 有序的元素下标，被比较的数的下标
        while j >= 0 and arr[j] > tmp:
            arr[j+gap] = arr[j]
            j -=gap                     #  控制被比较数的下标移动，以遍历有序的元素区
        arr[j+gap] = tmp
def hill_sort(arr):
    d = len(arr) //2
    while d >=1:
        hill_sort_insert(arr,d)
        print(arr)
        d //=2

res = [i for i in range(10)]
import random
random.shuffle(res)
hill_sort(res)
print(res)