import requests

""" 
基本概念：
    requests.get（url, headers=header, cookies=cookies, timeout=0.001）: 获取URL,添加请求头,添加cookies，设置响应时间
    requests.post: 发送post请求，除此之外还有 put,delete,option
    
    r.headers   查看响应头
    r.cookies   查看cookies
    r.content   获取非文本内容
    r.json      解码json文件格式
    r.history   重定向
    r.status_code 响应码 200,300,400,500
错误：
    遇到网络问题（如：DNS 查询失败、拒绝连接等）时，Requests 会抛出一个 ConnectionError 异常。
    如果 HTTP 请求返回了不成功的状态码， Response.raise_for_status() 会抛出一个 HTTPError 异常。
    若请求超时，则抛出一个 Timeout 异常。
    若请求超过了设定的最大重定向次数，则会抛出一个 TooManyRedirects 异常。
    所有Requests显式抛出的异常都继承自 requests.exceptions.RequestException 。

"""
# 基本概念
payload = {'key1': 'value1', 'key2': 'value2'}
headers = {'user-agent': 'my-app/0.0.1'}                    # 添加请求头
cookies = dict(cookies_are='working')                       # 发送cookies
r = requests.get("https://www.baidu.com", params=payload, headers=headers, cookies=cookies)  # params传递键值对给URL即？后面的内容
print(r.url)  # （https://www.baidu.com/?key1=value1&key2=value2）
r.encoding = 'utf8'
print(r.text)  # 打印获取的文本内容

# 通过r.contend 获取图片二进制文件，在通过其他模块打开
from PIL import Image
from io import BytesIO

i = Image.open(BytesIO(r.content))
