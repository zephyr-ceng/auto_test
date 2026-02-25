class Read:
    def read_file(self, file_path, a, b, c):
        s = []
        with open(file_path, 'a+', encoding='utf-8') as r_fP:
            r_fP.seek(0)  # 将光标设定在初始位置
            r = r_fP.readlines()  # 按行读取
            for i in r:
                rlist = i.split(":")  # 按“:”分隔开
                b.append(rlist[0])  # 存入列表a
                c.append(rlist[1])  # 存入列表b
                s.append(rlist[2])  # 存入列表c
        c = [j.strip() for j in s]

    def write_file(self, file_path, a, b, c):
        with open(file_path, 'a+', encoding='utf-8') as w_fp:
            w_fp.write(str(a) + ':' + str(b) + ':' + str(c))
