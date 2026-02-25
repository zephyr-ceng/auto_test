import os

print("********OS练习***********")
print("当前进程ID：", os.getpid)
print("当前进程的父进程ID：", os.getppid)
cwd = os.getcwd()
print("当前路径", cwd)
print("当前目录的文件：", os.listdir())
# root 路径；dirs 子目录列表，files 非子目录，topdown disnames修改与否，一般使用False
for root, dirs, files in os.walk(cwd, topdown=False):
    for name in files:
        print(name)
        print(os.path.join(root, name))
    for name in dirs:
        print(os.path.join(root, name))
