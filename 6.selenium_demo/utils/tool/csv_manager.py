# csv_manager.py
import csv
from pathlib import Path
from typing import List, Dict
from utils.tool.randomVal_manager import RandomValue

class PatientTestData:
    def __init__(self):
        self.random_value = RandomValue()


    def generate_minimum_test_cases(self) -> List[Dict[str, str]]:
        """生成最小覆盖测试用例集"""
        cases_num = 1
        numbered_cases = []
        base_cases = [
            # === 有效用例（正常场景）===
            {
                '用例类型': '有效用例',
                '用例描述': '正常数据-全部有效字段',
                '姓名': self.random_value.random_mixed_string(3,1),
                '生日': self.random_value.random_birthday(),
                '性别': self.random_value.random_between_gender(),
                '电话': self.random_value.random_phone_number(),
                '备注': self.random_value.random_mixed_string(20,0.5),
                '预期结果': '新增患者成功'
            },
            {
                '用例类型': '有效用例',
                '用例描述': '正常数据-姓名10字符',
                '姓名': self.random_value.random_mixed_string(10,1),
                '生日': self.random_value.random_birthday(),
                '性别': self.random_value.random_between_gender(),
                '电话': self.random_value.random_phone_number(),
                '备注': self.random_value.random_mixed_string(20,0.5),
                '预期结果': '新增患者成功'
            },
            {
                '用例类型': '有效用例',
                '用例描述': '边界值测试-备注120字符',
                '姓名': self.random_value.random_mixed_string(10,1),
                '生日': self.random_value.random_birthday(),
                '性别': self.random_value.random_between_gender(),
                '电话': self.random_value.random_phone_number(),
                '备注': self.random_value.random_mixed_string(120,0.5),
                '预期结果': '新增患者成功'
            },
            {
                '用例类型': '有效用例',
                '用例描述': '边界值测试-备注为空',
                '姓名': self.random_value.random_mixed_string(10,1),
                '生日': self.random_value.random_birthday(),
                '性别': self.random_value.random_between_gender(),
                '电话': self.random_value.random_phone_number(),
                '备注': '',
                '预期结果': '新增患者成功'
            },
            {
                '用例类型': '有效用例',
                '用例描述': '边界值测试-性别女',
                '姓名': self.random_value.random_mixed_string(10,1),
                '生日': self.random_value.random_birthday(),
                '性别':'女',
                '电话': self.random_value.random_phone_number(),
                '备注': self.random_value.random_mixed_string(120,0.5),
                '预期结果': '新增患者成功'
            },

            # === 无效用例（单个字段错误，其他字段正确）===
            # 1. 姓名无效测试
            {
                '用例类型': '无效用例',
                '用例描述': '姓名无效-空值',
                '姓名': '',
                '生日': self.random_value.random_birthday(),
                '性别': self.random_value.random_between_gender(),
                '电话': self.random_value.random_phone_number(),
                '备注': self.random_value.random_mixed_string(20, 0.5),
                '预期结果': '请填写患者姓名'
            },
            {
                '用例类型': '无效用例',
                '用例描述': '姓名无效-超过10字符',
                '姓名': self.random_value.random_mixed_string(11,1),
                '生日': self.random_value.random_birthday(),
                '性别': self.random_value.random_between_gender(),
                '电话': self.random_value.random_phone_number(),
                '备注': self.random_value.random_mixed_string(20,0.5),
                '预期结果': '姓名最多输入10个字符'
            },

            # 2. 生日无效测试
            {
                '用例类型': '无效用例',
                '用例描述': '生日无效-空值',
                '姓名': self.random_value.random_mixed_string(3,1),
                '生日': '',
                '性别': self.random_value.random_between_gender(),
                '电话': self.random_value.random_phone_number(),
                '备注': self.random_value.random_mixed_string(20,0.5),
                '预期结果': '请输入患者生日'
            },
            {
                '用例类型': '无效用例',
                '用例描述': '生日无效-格式错误(/)',
                '姓名': self.random_value.random_mixed_string(3,1),
                '生日': '1990/01/01',
                '性别': self.random_value.random_between_gender(),
                '电话': self.random_value.random_phone_number(),
                '备注': self.random_value.random_mixed_string(20,0.5),
                '预期结果': '请输入患者生日'
            },
            {
                '用例类型': '无效用例',
                '用例描述': '生日无效-格式错误(无分隔符)',
                '姓名': self.random_value.random_mixed_string(3,1),
                '生日': '19900101',
                '性别': self.random_value.random_between_gender(),
                '电话': self.random_value.random_phone_number(),
                '备注': self.random_value.random_mixed_string(20,0.5),
                '预期结果': '请输入患者生日'
            },
            {
                '用例类型': '无效用例',
                '用例描述': '生日无效-未来日期',
                '姓名': self.random_value.random_mixed_string(3, 1),
                '生日': '2199-12-12',
                '性别': self.random_value.random_between_gender(),
                '电话': self.random_value.random_phone_number(),
                '备注': self.random_value.random_mixed_string(20, 0.5),
                '预期结果': '请输入患者生日'
            },
            # 3. 性别无效测试
            {
                '用例类型': '无效用例',
                '用例描述': '性别无效-空值',
                '姓名': self.random_value.random_mixed_string(3,1),
                '生日': self.random_value.random_birthday(),
                '性别': '',
                '电话': self.random_value.random_phone_number(),
                '备注': self.random_value.random_mixed_string(20, 0.5),
                '预期结果': '请选择患者性别'
            },

            # 4. 电话无效测试
            {
                '用例类型': '无效用例',
                '用例描述': '电话无效-空值',
                '姓名': self.random_value.random_mixed_string(3,1),
                '生日': self.random_value.random_birthday(),
                '性别': self.random_value.random_between_gender(),
                '电话': '',
                '备注': self.random_value.random_mixed_string(20, 0.5),
                '预期结果': '请输入患者手机号'
            },
            {
                '用例类型': '无效用例',
                '用例描述': '电话无效-少于11位',
                '姓名': self.random_value.random_mixed_string(3,1),
                '生日': self.random_value.random_birthday(),
                '性别': self.random_value.random_between_gender(),
                '电话': '1556874721',
                '备注': self.random_value.random_mixed_string(20, 0.5),
                '预期结果': '手机号格式错误！'
            },
            {
                '用例类型': '无效用例',
                '用例描述': '电话无效-多于11位',
                '姓名': self.random_value.random_mixed_string(3,1),
                '生日': self.random_value.random_birthday(),
                '性别': self.random_value.random_between_gender(),
                '电话': '138001380001',  # 12位
                '备注': self.random_value.random_mixed_string(20, 0.5),
                '预期结果': '手机号格式错误！'
            },
            {
                '用例类型': '无效用例',
                '用例描述': '电话无效-含非数字',
                '姓名': self.random_value.random_mixed_string(3,1),
                '生日': self.random_value.random_birthday(),
                '性别': self.random_value.random_between_gender(),
                '电话': '1380013800a',
                '备注': self.random_value.random_mixed_string(20, 0.5),
                '预期结果': '手机号格式错误！'
            },

            # 5. 备注无效测试
            {
                '用例类型': '无效用例',
                '用例描述': '备注无效-超过120字符',
                '姓名': self.random_value.random_mixed_string(3,1),
                '生日': self.random_value.random_birthday(),
                '性别': self.random_value.random_between_gender(),
                '电话': self.random_value.random_phone_number(),
                '备注': self.random_value.random_mixed_string(130, 0.5),
                '预期结果': '备注不能超过120字符'
            }
        ]
        for case in base_cases:
            case_with_num = case.copy()
            case_with_num['用例编号'] = f'TC-VALID-{cases_num:03d}'
            numbered_cases.append(case_with_num)
            cases_num += 1
        return numbered_cases

    def save_to_csv(self, test_cases: List[Dict[str, str]], filename: str = 'test_patients_data.csv'):
        """保存测试用例到CSV文件"""
        # 确保data目录存在
        data_dir = Path(__file__).parent.parent / 'data'
        data_dir.mkdir(parents=True, exist_ok=True)

        filepath = data_dir / filename

        with open(filepath, 'w', newline='', encoding='utf-8-sig') as csvfile:
            fieldnames = ['用例编号','用例类型', '用例描述', '姓名', '生日', '性别', '电话', '备注', '预期结果']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            for test_case in test_cases:
                writer.writerow(test_case)

        print(f"✓ 测试用例已保存到: {filepath}")

        # 统计信息
        valid_cases = sum(1 for case in test_cases if case['用例类型'] == '有效用例')
        invalid_cases = sum(1 for case in test_cases if case['用例类型'] == '无效用例')

        print(f"✓ 生成测试用例总数: {len(test_cases)}")
        print(f"✓ 有效用例数: {valid_cases}")
        print(f"✓ 无效用例数: {invalid_cases}")

        return filepath

    @staticmethod
    def read_to_csv(filename='test_patients_data.csv'):
        """从CSV文件读取测试用例"""
        # 确保data目录存在
        data_dir = Path(__file__).parent.parent / 'data'
        filepath = data_dir / filename

        if not filepath.exists():
            print(f"❌ CSV文件不存在: {filepath}")
            print("请先运行 save_to_csv() 生成测试数据")
            return []

        cases = []
        try:
            with open(filepath, 'r', encoding='utf-8-sig') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    cases.append(dict(row))

            print(f"✓ 成功从 {filepath} 读取 {len(cases)} 条测试用例")

        except Exception as e:
            print(f"❌ 读取CSV文件失败: {e}")

        return cases


# 使用示例
if __name__ == "__main__":
    generator = PatientTestData()

    # 生成最小测试用例并保存到CSV
    generator.save_to_csv(generator.generate_minimum_test_cases(),'test_patients_random.csv')

    # 显示测试用例概览
    print("\n" + "=" * 80)
    print("测试用例概览:")
    print("=" * 80)
    loaded_cases = generator.read_to_csv('test_patients_random.csv')

    for i, case in enumerate(loaded_cases, 1):
        print(f"\n[{i}] {case['用例描述']}")
        print(f"   编号：{case['用例编号']}")
        print(f"   类型: {case['用例类型']}")
        print(f"   姓名: {case['姓名']} (长度: {len(case['姓名'])})")
        print(f"   生日: {case['生日']}")
        print(f"   性别: {case['性别']}")
        print(f"   电话: {case['电话']} (长度: {len(case['电话'])})")
        print(f"   备注: {case['备注'][:30]}..." if len(case['备注']) > 30 else f"   备注: {case['备注']}")
        print(f"   预期: {case['预期结果']}")