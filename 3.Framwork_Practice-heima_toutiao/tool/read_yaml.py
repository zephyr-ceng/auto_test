# yaml 的数据读取
import yaml
from path_save import SavePath


def read_yaml(filename):
    path = SavePath()
    dir_path = path.save_path("data", filename)
    arr = []
    # 获取文件流
    with open(dir_path, 'r', encoding='utf-8') as f:
        f.seek(0)
        for i in yaml.safe_load(f).values():
            arr.append(tuple(i.values()))
    return arr

