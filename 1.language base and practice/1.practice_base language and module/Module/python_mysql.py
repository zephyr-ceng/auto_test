# python mysql 处理
import pymysql

db = pymysql.connect(host='',  # 链接位置
                     user="",  # 用户
                     password="123",  # 密码
                     database="")  # 数据库对象
"""
可以使用pandas读取：
    db = pymysql.connect(host='localhost', user="uaer_name", password='123', database="databse_name", charset='utf8')
    sql = ""        # sql语句
    res = pd.read_sql(sql=sql, con=db)        # 读取SQL数据文件
    print(res)
"""

cursor = db.cursor()
sql = ""
try:
    cursor.execute(sql)  # 使用execute执行SQL查询
    db.commit()  # 提交到数据库执行
    data = cursor.fetchone()  # 查询单条数据
    res = cursor.fetchall()  # 查询所有数据
    for row in res:
        fname = row(0)
        lname = row(1)
        age = row(2)
        sex = row(3)
        income = row(4)
        print(f"fname={fname}, lname={lname} age={age}, sex={sex}, income= {income}")
except:
    db.rollback()  # 发生错误就回滚
    print("error: data")

db.close()  # 关闭数据库

"""
sql语句：
    创建：create table employee(
         first_name char(20) not null,
         last_name char(20),
         age int,
         sex char(1)
         income float 
    )
    插入：insert info employee(first_name,last_name,age,sex,income)
         values("make","Mohan",20,"M",2000)
         
    查询：SELECT * FROM EMPLOYEE \ WHERE INCOME > %s" % (1000)
    
    更新：update employee set age = age +1 where sex = 'M'
    
    删除：delete from empoyee where age > '20'
    
常见报错：
    interfaceError 接口模块错误
    dataError 数据处理时的错误，如：除零，数据超范围
    operationalError 操作数据库发生的错误，如：断联，数据库未找到
    programmingError 程序错误 如：表未找到，语法错误，参数错误等 
"""
