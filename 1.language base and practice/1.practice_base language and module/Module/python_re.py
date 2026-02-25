# 正则表达式
import re

res = re.match('www', 'www.huawei.com')
print(res)
print(re.match('www', 'www.huawei.com').span())  # 起始位置匹配
print(re.match('com', 'www.huawei.com'))  # 不在起始位置匹配
"""
<re.Match object; span=(0, 3), match='www'>
(0, 3)
None
"""
print('***************************')
print(re.search('www', 'www.huawie.com'))
print(re.search('com', 'www.huawie.com'))
"""  
<re.Match object; span=(0, 3), match='www'>
<re.Match object; span=(11, 14), match='com'>
"""

print('______________________________')
pattern = re.compile(r'\d+')  # 用于至少匹配一个字符
n = pattern.match('one12twothrer34four')  # 查找头部
print(n)

m = pattern.search('one12twothrer34four')
print(m)
print(m.group())
"""
None
<re.Match object; span=(3, 5), match='12'>
12
"""
print('--------------------------')
# 匹配邮箱
str_ = "我的邮箱是python998@icu.com"
s = re.findall(r'[A-Za-z0-9]+@[A-Za-z0-9]+\.com', str_)
print(s)
# ['python998@icu.com']

# URL 查询
str1 = "我的主页是:http://www.python.org"
s = re.findall(r'[a-zA-Z]+://[^\s]*', str1)
print(s)
# ['http://www.python.org']

# 省份证
str2 = '我的身份证是:12345678901234567X'
k = re.findall(r'(\d{6})(\d{4})(\d{2})(\d{2})(\d{3})([0-9]|X)', str2)
print(k)
print(''.join(k[0]))
# [('123456', '7890', '12', '34', '567', 'X')]
# 12345678901234567X

# 贪婪模式相关
HTML = "aa<div>test1</div><div>test2</div>cc"
res = re.search("<div>.*</div>", HTML)
print(res.group())
res = re.search("<div>.*?</div>", HTML)
print(res.group())

# <div>test1</div><div>test2</div>
# <div>test1</div>
