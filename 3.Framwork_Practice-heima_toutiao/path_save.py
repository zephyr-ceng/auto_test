
# 文件的保存路径
import os


class SavePath(object):
    def save_path(self, level, file_name):
        """ 动态目录的获取，level 兄弟目录或兄弟子目录，name 文件名 """
        dir_path = os.path.dirname(__file__)
        file_path = dir_path + os.sep + level + os.sep + file_name      # os.sep 动态获取斜杠
        return file_path


# 测试
# if __name__ == '__main__':
#     path = SavePath()
#     path.save_path("log", "run.log")
