# 插入排序 2_insert sort
def insert_sort(arr):
    for i in range(1, len(arr)):  # i 表示元素下标 [2,3,4,5,1,9,7,90,45,32]
        temp = arr[i]  # 将arr[i]处的值赋给temp
        j = i - 1  # 已经排好序列的元素下标，指向最后一位

        # 遍历已经排好序列的元素区，与最新获得的元素挨个比较，大的后移，小的不动
        # 例如：[2,3,4,5,1,9,7,90,45,32] 得到元素1，
        # 先与5判定，然后与4,3,2,判定（1<5）结果为真,
        # 将得到元素的那个位置赋值为前面的那个元素最后将1，赋给数组元素2的前面
        while arr[j] > temp and j >= 0:
            arr[j + 1] = arr[j]
            j -= 1  # 逐渐减小，控制排好序的元素的下标移动
        arr[j + 1] = temp  # 将temp赋值到那个位置
    return arr


res = insert_sort([9, 8, 7, 6, 5, 4, 3, 2, 1])
print(res)
