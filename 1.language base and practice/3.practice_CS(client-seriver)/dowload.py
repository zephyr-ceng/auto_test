import socket


def server_run():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("ip", "port"))
    s.listen(5)
    while True:
        conn, addr = s.accept()
        print(addr)
        while True:
            try:
                res = conn.recv(1024)  # 接收客户端发送的信息
                if not res:  # 解决linux的报错
                    break
                print(res.decode('utf-8').split())  # 解码，按空格分隔
                """ 添加其他功能[1] """
            except ConnectionResetError:  # 解决windows的报错
                break
        conn.close()


def client_run():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("server_ip", "server_port"))
    while True:
        msg = input(">>: ") # 等待输入
        if not msg:
            continue
        s.send(msg.encode('utf-8'))  # 发送消息   第一次挥手
        """ 添加其他功能[1] """
    s.close()  # 关闭
