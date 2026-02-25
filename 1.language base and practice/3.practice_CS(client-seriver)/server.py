# 网络编程之 socket 编程
# server 服务端
# TCP协议套接字，实现json文本传输
import socket
import struct
import os
import json

dir_path = r"./server"


def get(conn, cmds):
    file_name = cmds[1]
    # 文件头，包含文件大小等
    head_dic = {
        "filename": "package.json",
        "filesize": os.path.getsize(r"%s/%s" % (dir_path, file_name))
    }
    header_bytes = json.dumps(head_dic).encode('utf-8')  # 编码为json-bytes
    conn.send(struct.pack('i', len(header_bytes)))  # 发送文件头的长度
    conn.send(header_bytes)  # 发送文件头
    # 发送真实数据
    with open("%s/%s" % (dir_path, file_name), "rb") as f:
        conn.send(f.read())


def run():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # 实例化socket对象
    s.bind(("127.0.0.1", 8087))  # 链接地址
    s.listen(5)  # 监听窗口

    # 链接循环
    while True:
        conn, addr = s.accept()  # 等待链接

        # 通信循环
        while True:
            try:
                res = conn.recv(8096)  # 接收文件大小
                if not res:  # 解决linux
                    break
                # 信息处理
                cmds = res.decode("utf-8").split()
                if cmds[0] == "get":
                    get(conn, cmds)

            except ConnectionResetError:  # windows系统报错解决
                break
        conn.close()


if __name__ == '__main__':
    run()
