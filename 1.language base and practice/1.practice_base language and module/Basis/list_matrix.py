"""
对M ，N 的列表实现效果：
var = [2,4,6,8,6,9 ……]  / 即将m[1][1]与N[1][1]相乘，M[1][2]与N[1][2]相乘，写入列表var  …… 【1】
res = [[2,3,6,8],[6,9,12,15]……] 对var列表 每次取4个元素重新组成新的嵌套列表			   【2】
"""
M = [[1, 2, 3, 4], [2, 3, 4, 5], [6, 7, 8, 9]]
N = [[2, 2, 2, 2], [3, 3, 3, 3], [4, 4, 4, 4]]
var = []
# var = [i*j for m,n in zip(M,N) for i,j in zip(m,n)]
# print(var)
var = []
for m, n in zip(M, N):
    for i, j in zip(m, n):
        var.append(i * j)

print(var)
res = []
for i in range(0, len(var), 4):
    res.append(var[i:i + 4])
print(res)
gnt = (x for x in range(4))
print(gnt)
print(tuple(gnt))

print("*********************")
my_text = "i love you ,i love you"
char_text = {c: my_text.count(c) for c in my_text}
print(char_text)
