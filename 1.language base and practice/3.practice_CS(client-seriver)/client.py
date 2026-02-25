# socket 编程之客户端
# 实现json文件传输
import socket
import struct
import json

dowload_dir = r"../notwork/client/"


def run():
    serves = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # 创建对象
    serves.connect(("127.0.0.1", 8087))  # 建立链接
    while True:
        msg = input(">>: ")  # 等待输入
        if not msg:
            continue
        serves.send(msg.encode('utf-8'))  # 发送消息   第一次挥手
        cmds = msg.split()
        if cmds[0] == "get":
            get(serves, cmds)
    serves.close()  # 关闭


def get(serves, cmds):
    obj = serves.recv(4)  # 接受文件头长度
    header_size = struct.unpack('i', obj)[0]

    header_bytes = serves.recv(header_size)  # 再收文件头
    header_json = header_bytes.decode('utf-8')

    header_dic = json.loads(header_json)  # 读取文件
    print(header_dic)

    total_size = header_dic["filesize"]  # 接收到数据的长度
    filename = header_dic['filename']  # 真时数据大小
    path = dowload_dir + filename
    with open(path, "wb") as f:
        recv_size = 0
        while recv_size < total_size:
            line = serves.recv(1024)  # 接收数据
            f.write(line)
            recv_size += len(line)
            print(f"总大小：{total_size},下载量为{recv_size}")


if __name__ == '__main__':
    run()
