# json文件读取
import json
import pandas as pd

"""
标准格式化输出json文件:
1、pandas:
    df = pd.read_json() 将json文件转为python对象，为DataFrame格式
        df.to_string()  返回str格式
2、json and pandas:
    先用open打开，然后用json.loads()转为python对象，
    然后使用pd.DataFrame()格式化输出
3、遇到内嵌的json文件:
    导入 pandas,json
    with open打开（as f），data = json.loads(f.read())读取，
    展开内嵌: df = pd.json_normalize(data,record_pyth=["xxxx"],meta=["yy","yy"]) 
    xxx代表内嵌的行,  mate表示在末尾添加yy列,可在mate中用 ‘.’的方式打开嵌套    
说明:
json:
    json.dumps() 将python对象编码为json对象 返回str格式
    json.loads() 将json对象解码为python对象 返回list格式
Demjson:
    encode()    将python对象编码为json文件
    decode()    将json对象解码为python对象
pandas:
    pd.read_csv()       读取csv
    pd.to_csv()         写入csv
    
    pd.read_excel()     读取excel
    pd.to_excel()       写入excel

    pd.read_json()      读取json，可读取url的json文件
    pd.to_json()        写入json文件
    

"""
# data 字典嵌套列表
data = [
    {
        "id": "A001",
        "name": "菜鸟教程",
        "url": "www.runoob.com",
        "likes": 61
    },
    {
        "id": "A002",
        "name": "Google",
        "url": "www.google.com",
        "likes": 124
    },
    {
        "id": "A003",
        "name": "淘宝",
        "url": "www.taobao.com",
        "likes": 45
    }
]


file_json = r"./user.json"


# 通过open打开
def read_json(file_json):
    """ 使用open-json 读取json文件 """
    with open(file_json, 'r+', encoding='utf-8') as f_json:
        result = json.load(f_json)  # type(result)--> <class 'list'>
        df = pd.DataFrame(result)   # 格式化输出json文件
        print(df)

        # 将python对象编码为json 字符串
        res = json.dumps(result)    # <class 'str'>
        print("res=", type(res))
        print(res)


print("__________________")
# 通过pandas读取
df2 = pd.read_json(file_json)
print("df=", type(df2))
print(df2)  # <class 'pandas.core.frame.DataFrame'>

print("***************")
print("df.to_string()=", type(df.to_string()))  # <class 'str'>
print(df.to_string())


print("########################")
print(pd.DataFrame(data))       # 直接通过DataFrame读取字典嵌套列表，格式化输出
