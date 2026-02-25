# numpy模块
import numpy as np
"""
np.array(object,dtype,copy,order,subok,ndmin)
    object: 数组或嵌套的数列；dtype数据类型
    copy: 是否复制  order: 创建数组的样式
    subok: 返回一个与基类类型 一致的数组；ndmin指定生成数组的最小维度
np.dtype()类型转换
list.reshape() 转换行列
list.shape: 返回数组list的行列数
list.size:元素个数
list.arange():同range
np.tanspose():反向
np.clip():  
np.zeros(),np.ones(),np.eye(),np.arange() 全0数组，全1数组，对称数组(行列标相等)，递增数组
np.zeros_like(list) 把传入的list全部变为0
np.ones_like(list) 把传入的list数全部变为1
np.linspace() 控制数组的元素个数、

math类 np.sin()
sin,cos,tan,dot【矩阵】,sum,min,max,argmin.argmax
mean[平均值]，average,median,cumsum累加,diff累差
nonzero 非0的数


"""

s = np.array([1,2,3,4])
a = np.array([[1,2,3],
              [2,3,4],
              [3,4,5]])
print(s.shape)
print(a.shape)
arr_zero = np.zeros((3,4))
arr_r = np.arange(2.0,20,.2)
print(arr_r)
arr_r = np.zeros_like((3,4))
print(arr_r)