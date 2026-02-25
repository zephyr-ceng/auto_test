# 冒泡排序：2_Bubble sort 适合列表基本有序；O(n^2)

def bubble_sort(arr):
    for i in range(len(arr) - 1):  # i 表示第i趟 共 n 趟
        exchange = False  #
        for j in range(0, len(arr) - i - 1):  # j 表示元素的比较次数
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                exchange = True
        print(arr)
        # 如果没有发生交换，那么说明列表已经有序，不需要排序了 
        if not exchange:
            return arr
    return arr


res = bubble_sort([2, 4, 6, 7, 8, 3, 340, 1])
print(res)

# 列表已经基本有序
res2 = bubble_sort([1, 2, 3, 4, 5, 6, 7, 8, 9])
print(res2)
# out: [1, 2, 3, 4, 6, 7, 8, 340]
