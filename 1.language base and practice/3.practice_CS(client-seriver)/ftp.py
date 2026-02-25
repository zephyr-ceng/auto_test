# 邮件件收发
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from email.header import Header


def ftps():
    # 邮箱登录
    sm = smtplib.SMTP_SSL("smtp.126.com")
    sm.login("zfq0829@126.com", "XQMEAUIKXGSMPDGW")
    msg = email()
    sm.sendmail('zfq0829@126.com', 'Souny_z@163.com', msg.as_string())


def email():
    em = MIMEMultipart()  # 创建邮件对象
    title = Header("测试", "utf-8").encode()
    em["subject"] = title  # 主题对象
    em['from'] = 'zfq0829@126.com'  # 邮件发送的名字
    em['to'] = 'Souny_z@163.com'  # 邮件接收人
    # 邮件内容
    text = MIMEText("这是个邮箱测试", "plain", "utf-8")

    # 图片添加
    image_data = open('files/image.jpg', 'rb').read()  # open二进制读取图片
    image = MIMEImage(image_data)
    image["Content-Disposition"] = "attachment; filename='image.jpg'"

    # 添加文件附件
    file1 = MIMEText(open('files/test.txt', 'rb').read(), 'base64', 'utf-8')
    file1["Content-Disposition"] = 'attachment; filename="test.txt"'

    # 在邮件中添加文本，附件，图片等
    em.attach(file1)
    em.attach(image)
    em.attach(text)
    return em


def img():
    # 图片添加
    image_data = open('files/image.jpg', 'rb').read()  # open二进制读取图片
    image = MIMEImage(image_data)
    image["Content-Disposition"] = "attachment; filename='image.jpg'"


if __name__ == '__main__':
    ftps()
