from datetime import date
import random
import string

class RandomValue:

    @staticmethod
    def random_mixed_string(length=10, chinese_ratio=0.5):
        """生成包含中文的混合字符串

        Args:
            length: 字符串总长度
            chinese_ratio: 中文字符占比 (0-1之间)
        """
        result = []

        # 英文部分（字母和数字）
        english_chars = string.ascii_letters + string.digits

        # 中文部分（常用汉字Unicode范围）
        # 常用汉字范围：0x4e00-0x9fa5 (20902个汉字) 0x6D4E 7600字
        chinese_start = 0x4e00
        chinese_end = 0x6D4E


        # 计算需要的中文字符数
        chinese_count = int(length * chinese_ratio)
        english_count = length - chinese_count

        # 生成中文
        for _ in range(chinese_count):
            # 随机选择一个汉字
            chinese_char = chr(random.randint(chinese_start, chinese_end))
            result.append(chinese_char)

        # 生成英文
        for _ in range(english_count):
            result.append(random.choice(english_chars))

        # 打乱顺序
        random.shuffle(result)

        return ''.join(result)

    @staticmethod
    def random_phone_number():
        """ 生成随机手机号 """
        prefixes = [
            '130', '131', '132', '133', '134', '135', '136', '137', '138', '139',
            '145', '147', '149', '150', '151', '152', '153', '155', '156', '157', '158', '159',
            '166', '167', '170', '171', '172', '173', '174', '175', '176', '177', '178',
            '180', '181', '182', '183', '184', '185', '186', '187', '188', '189',
            '191', '198', '199'
        ]
        # 随机选择号段
        prefix = random.choice(prefixes)

        # 生成后8位随机数字
        suffix = ''.join([str(random.randint(0, 9)) for _ in range(8)])
        return prefix + suffix

    @staticmethod
    def random_between_gender():
        """ 随机返回任意性别 """
        return random.choice(['男','女'])

    @staticmethod
    def random_birthday():
        return date.today()

if __name__ == '__main__':
    print("有效数据生成")
    random_str = RandomValue.random_mixed_string(10,1) # 姓名 备注
    random_phone = RandomValue.random_phone_number() # 手机号
    random_between_gender = RandomValue.random_between_gender('男', '女') # 性别
    random_birthday = RandomValue.random_birthday()
    print(f"random_str: {random_str}")
    print(f"random_phone: {random_phone}")
    print(f"random_between_gender: {random_between_gender}")
    print(f"random_birthday: {random_birthday}")
