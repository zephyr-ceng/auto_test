# 快速排序
def Quicksort(arr):
    # 基线条件
    if len(arr) < 2:
        return arr
    else:
        pivot = arr[0]  # 递归条件
        # less 从1开始遍历arr 获得比pivot小或等于的数
        # grrter 从1开始遍历arr 获得比pivot大的数
        less = [i for i in arr[1:] if i <= pivot]
        grrater= [i for i in arr[1:] if i > pivot]
        # 使用递归来排序，
        print(less,pivot,grrater)
        return Quicksort(less) + [pivot] + Quicksort(grrater)

res = Quicksort([3,5,7,1,0,79,9])
print(res)

# out: [0, 1, 3, 5, 7, 9, 79]
"""
过程如下:
[1, 0] 3 [5, 7, 79, 9]
[0] 1 []
[] 5 [7, 79, 9]       
[] 7 [79, 9]
[9] 79 []
[0, 1, 3, 5, 7, 9, 79]
"""