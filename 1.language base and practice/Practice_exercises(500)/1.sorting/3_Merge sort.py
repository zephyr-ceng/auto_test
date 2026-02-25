# 归并排序：Merge sort
def merge(arr,low,mid,high):
    # 左右两边基本有序，在两边挨个比较大小
    i = low
    j = mid+1
    ltmp = []
    # 只要左右两边都有数，添加较小的那个数
    while i<=mid and j<=high:
        if arr[i] < arr[j]:
            ltmp.append(arr[i])
            i +=1
        else:
            ltmp.append(arr[j])
            j = j+1
    # while执行完，肯定有一部分没数了

    # 左侧还有数
    while i<=mid:
        ltmp.append(arr[i])
        i +=1
    # 右侧还有数
    while j<=high:
        ltmp.append(arr[j])
        j +=1
    # 最后将ltmp赋值给arr
    arr[low:high+1] = ltmp

def merge_sort(arr,low,high):
    if low < high:
        # 逐次将列表分为最小的列表，变为一个元素的列表
        # 在调用在逐次调用merge比较两侧的数进行归并
        mid = (low +high)//2
        merge_sort(arr,low,mid)
        merge_sort(arr,mid+1,high)
        merge(arr,low,mid,high)

arr = [i for i in range(100)]
import random
random.shuffle(arr)
merge_sort(arr,0,len(arr)-1)
print(arr)
