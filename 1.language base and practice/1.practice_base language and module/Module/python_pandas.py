# pandas
import pandas as pd

"""
pd.Series(data,index,dtype) data可以是数组和字典，index为索引，dtype数据类型float64
pd.Dataframe(np.array,index = time,columns = [a,b,c,d]) 
Dataframe() 可以看做为Series 组成
    data：一组数据(ndarray、series, map, lists, dict 等类型)。
    index：索引值，或者可以称为行标签。
    columns：列标签，默认为 RangeIndex (0, 1, 2, …, n) 。
    dtype：数据类型。
    copy：拷贝数据，默认为 False。
"""
sites = {1: "Google", 2: "Runoob", 3: "Wiki"}
myvar = pd.Series(sites, index=[1, 2], name="RUNOOB-Series-TEST")
print(myvar)

data = {
    "calories": [420, 380, 390],
    "duration": [50, 40, 45]
}

df = pd.DataFrame(data, index=["day1", "day2", "day3"])
# 指定索引
print(df.loc["day2"])
