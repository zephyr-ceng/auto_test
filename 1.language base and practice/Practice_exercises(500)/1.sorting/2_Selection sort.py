# 选择排序
def Findsmallest(arr):
    # 获取第一个数的值与索引
    smallest = arr[0]
    smallest_index = 0
    for i in range(0,len(arr)):
        # 遍历这个列表，将每个值与第一个值比较，以获得最小的值，然后返回这个值的索引
        if arr[i] < smallest:
            smallest = arr[i]
            smallest_index = i
    return smallest_index
def SelectionSort(arr):
    new_arr = []
    for i in range(len(arr)):
        # 遍历这个数组arr 调用findsmallest获得最小的值，然后将这个值从原先的列表中删除赋给新的列表
        # 直到遍历完数组
        smallest = Findsmallest(arr)
        new_arr.append(arr.pop(smallest))
    return new_arr

res = SelectionSort([3,1,5,7,8,0,3,6])
print(res)


# 改进方式：会少申请一个列表变量
def Selection_sort(arr):
    # 遍历整个数组
    for i in range(len(arr)-1):
        min_index = i   # 最小的坐标值为最小
        # 遍历除当前i 以外的数
        for j in range(i+1,len(arr)):
            # 判定两值的大小
            if arr[i] > arr[j]:
                min_index = j 
        arr[i],arr[min_index] = arr[min_index],arr[i]
    return arr
res = Selection_sort([3,1,5,7,8,0,3,6])
print(res)
# out: [0, 1, 3, 3, 5, 6, 7, 8]
