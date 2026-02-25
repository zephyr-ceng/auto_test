# 二分法 dichotomy
def binary_search(array, item):
    low = 0
    high = len(array) - 1

    while low <= high:
        # 每次的mid都获取到列表的中间值的下标
        mid = (low + high) // 2
        guess = list[mid]  # 获取对应的坐标的值
        if guess == item:
            return guess
        elif guess > item:
            high = mid - 1
            print(f"{guess} 数字太大了")
        else:
            low = mid + 1
            print(f"{guess} 数字太小了")
    return None


ls = []
for i in range(1, 101):
    ls.append(i)
res = binary_search(ls, 5)
print(res)
# 七步出结果
"""
50数字太大了
25数字太大了
12数字太大了
6数字太大了 
3数字太小了 
4数字太小了 
5
"""


# 二分法中的数组是有序的
# 二分法拓展——leedcode 33.旋转数组找mid 即 在局部有序的数组中使用二分法
# 在nums中获取target的下标
def get_mid(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        # 重点理解，左右同理，如果都没有就返回-1

        # 判定当前所取得的nums[mid]与nums[left] 比较
        # mid处的值大，再判定所取值是否在left ~ mid之间，
        # 在的话将right调至mid-1处，不在将left调至mid+1处

        # mid处小，判定是否在right侧，在就将left+1,不在就将right-1
        elif nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if nums[mid] < target <= nums[right]:
                left += 1
            else:
                right -= 1
    return -1
