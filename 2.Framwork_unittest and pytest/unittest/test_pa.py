import unittest
from parameterized import parameterized
import math


# parameterized 参数化传递，将数据存放一起，逐个传递到测试用例中测试
class TestPa(unittest.TestCase):
    @parameterized([
        (2, 2, 4),
        (1, 9, 1),
        (2, 3, 8),
        (0, 9, 0),
    ])
    def test_pow(self, base, exponent, expected):
        self.assertEqual(math.pow(base, exponent), expected)


class TestMathUnitTest(unittest.TestCase):
    @parameterized.expand([
        ("negative", -1.5, -2.0),
        ("integer", 1, 1.0),
        ("large fraction", 1.6, 1),
    ])
    def test_floor(self, name, inputs, expected):
        self.assertEqual(math.floor(inputs), expected)
