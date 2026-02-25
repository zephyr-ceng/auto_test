# 堆排序 ：Heap sort
def sift(arr,low,high):
    # arr是列表，low根节点，high：堆的最后一个节点
    i = low         # 根节点
    j = 2*i+1       # 左子节点，2i+2：右子节点
    tmp = arr[low]
    while j<= high: # j 处只要有数
        # high表示列表的最后一个元素，j+1表示右节点
        # 先判定右节点是否是最后一个元素，在比较两节点数的大小
        # 然后取较大的值
        if j+1<=high and arr[j+1] > arr[j]:
            j = j+1
        else:
            pass
        # 判定所取得的节点数是否大于tmp
        if arr[j] > tmp:
            arr[i] = arr[j]
            i = j           # 往下看一层
            j = 2*i+1
        else:
            arr[i] = tmp
            break
        
    arr[i] = tmp

def heap_sort(arr):
    n = len(arr) 
    # 最后一个元素的为n-1,最后一个元素的父节点为(n-1-1)//2
    # 建大顶堆
    for k in range((n-2)//2,-1,-1):
        # i 表示建堆的时候调整的根的下标
        sift(arr,k,n-1)
    print(arr)
    # 对整个堆进行排序，倒着遍历
    for m in range(n-1,-1,-1):
        arr[0],arr[m] = arr[m],arr[0]
        sift(arr,0,m-1)
        
res = [i for i in range(10)]
import random
random.shuffle(res)
heap_sort(res)
print(res)