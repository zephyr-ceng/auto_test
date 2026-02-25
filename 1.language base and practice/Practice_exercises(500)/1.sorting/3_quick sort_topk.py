# 快速排序-tipk 取前K个元素

def location(arr,low,high):
    # arr是列表
    i = low             # 根节点下标
    j = 2*i+1           # 左节点下标
    tmp = arr[low]
    # 判定子节点那个小,将小的书放置堆顶
    while j<=high :
        if j+1<= high and arr[j+1] < arr[j]:
            j = j+1
        else:
            pass
        if arr[j] < tmp:
            arr[i] = arr[j]
            i = j
            j = 2*i+1
        else:
            arr[i] = tmp
            break
    arr[i] = tmp

def topk(arr,k):
    heap = arr[0:k]
    print(heap)
    # 先对heap进行小底堆创建
    # k-2//2表示父节点的下标
    for i in range((k-2)//2,-1,-1):
        # i 表示建堆的时候调整的根的下标
        location(heap,i,k-1)
    print(heap)
    # 与原列表进行比较创建序列
    for s in range(k,len(arr)):
        if arr[s] > heap[0]:
            heap[0] = arr[s]
            location(heap,0,k-1)
    print(heap)
    # 遍历heap创建小顶堆
    for j in range(k-1,-1,-1):
        heap[0],heap[j] = heap[j],heap[0]
        location(heap,0,j-1)
    # 返回heap
    return heap

res = [i for i in range(10)]
import random
random.shuffle(res)
print(res)
km = topk(res,5)
print(km[::-1])

        