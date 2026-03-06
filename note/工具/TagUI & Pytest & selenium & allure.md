# 常用软件包

Xpath 定位工具：[SelectorsHub——测试员免费生产力提升工具](https://selectorshub.com/)

windows 系统编码GBK修改UTF-8：https://blog.csdn.net/lyyybz/article/details/120782669

自动化测试参考手册：[测试开发笔记 — 测试开发小记 0.1.0 文档](https://devtest-notes.readthedocs.io/zh/latest/index.html)

PO模式：

![image-20220318091029318](assets/image-20220318091029318.png)

## TAGUI

TagUI 手册：[开源RPA TagUI 中文网 By：上海数员RPA](http://www.tagui.com.cn/index.html)

安装tagUI： [TagUI开发环境安装 — TagUI By：上海数员RPA](http://www.tagui.com.cn/setup.html)

Python 中使用TagUI: [GitHub - tebelorg/RPA-Python: Python package for doing RPA](https://github.com/tebelorg/RPA-Python)

基本使用： [TagUi代码块 — TagUI By：上海数员RPA](http://www.tagui.com.cn/codes.html)

项目案例参考附件**“ 4.TAGUI_Demo ”**

### Selenium

Selenium 手册：[Selenium with Python中文翻译文档 — Selenium-Python中文文档 2 documentation](https://selenium-python-zh.readthedocs.io/en/latest/)

实际案例参考：" 5.Selenium_Test "

**PO模式的快速demo创建: " selenium_demo "**

````py
demo
├─ config
│  └─ config.ini   # 系统配置含远程、目录等配置
├─ data
│  ├─ data
│  │  └─ test_patients.csv # 测试数据
│  ├─ locators             # 定位的元素集,以Yml格式存储
├─ logs                     # 日志及截图
│  ├─ log
│  │  └─ run.log
│  └─ screenshots			# 截图
├─ pages                    # 实际测试页面的Page对象
├─ readme.md                
├─ tests                    # 对应每个Page
└─ utils                    # 基本工具
   ├─ base
   │  ├─ base_page.py		# 基础Page方法封装
   │  ├─ element.py			# ele 定位方法集
   │  ├─ locator_manager.py # yaml中元素定位处理
   │  └─ wait.py			# 基本等待事件，用于元素的等待
   └─ tool
      ├─ cookie_manager.py  # 登录token的获取
      ├─ csv_manager.py		# csv测试数据生成
      ├─ driver_manager.py  # driver 获取（远程）
      ├─ logger_manager.py  # 日志处理
      ├─ path_manager.py 	# 路径处理，如yaml,log,screen
      └─ randomVal_manager.py # 随机数据生成
````



### PyTest

PyTest手册： [Pytest 使用手册 — learning-pytest 1.0 文档](https://learning-pytest.readthedocs.io/zh/latest/index.html)

```py
import pytest
from tagUI.patient_manager import Patients
from utils.csv_manager import PatientTestData
from utils.random_value import RandomValue
from tagUI.user_login import User

@pytest.fixture(scope="session")
def driver():
    patient = Patients()
    user = User()
    user.login()
    yield patient
    user.close()


class TestPatient:

    @pytest.mark.skip(reason = '表单唯一性变更') # skip 跳过测试
    def test_create_Patient_null(self, driver):
        p = driver
        res = p.create_patient_null()
        if len(res) ==  3:
            assert res[0] == "请填写患者姓名",f"患者姓名为空测试失败，实际值为：{res[0]}"
            assert res[1] == "请输入患者生日",f"患者生日为空测试失败，实际值为：{res[1]}"
            assert res[2] == "请输入患者手机号",f"患者手机号为空测试失败，实际值为：{res[2]}"
        else:
            p.take_screenshot("create_Patient_null")

    @pytest.mark.skip(reason='表单唯一性变更')
    @pytest.mark.parametrize('case',  [case for case in PatientTestData().read_to_csv('test_patients.csv') if case['用例类型'] == '有效用例']) # 读取CSV文件的测试用例进行参数化测试
    def test_create_patient(self,driver,case):
        """ 测试患者的完成新建流程 """
        p = driver
        name = case['姓名']
        birthday = case['生日']
        telephone = case['电话']
        gender = case['性别']
        desc = case['备注']
        preset = case['预期结果']
        result = p.create_patient_effective(name,birthday,telephone,gender,desc)
        assert 'patientID' in result[0], f"URL中未包含patientID,实际href:{result[0]}" # 创建成功后的患者ID
        assert result[1] == preset, f"创建患者失败，实际弹窗信息为：{result[1]}" # 创建成功的弹窗信息

    @pytest.mark.skip(reason='表单唯一性变更')
    @pytest.mark.parametrize('case',  [case for case in PatientTestData().read_to_csv('test_patients.csv') if case['用例类型'] == '无效用例'])
    def test_create_patient_invalid(self,driver,case):
        """ 测试表单的错误提示 """
        p = driver
        name = case['姓名']
        birthday = case['生日']
        telephone = case['电话']
        gender = case['性别']
        desc = case['备注']
        preset = case['预期结果']

        result = p.create_patient_invalid(name, birthday, telephone, gender, desc)
        assert result == preset, f"创建患者失败，实际提示信息为：{result}"  # 创建失败后的提示信息断言

    @pytest.mark.skip(reason = '表单唯一性变更')
    def test_edit_patient_info_effective(self,driver):
        p = driver
        random_value = RandomValue()
        name = random_value.random_mixed_string(5)
        birthday = random_value.random_birthday()
        phone = random_value.random_phone_number()
        gender = random_value.random_between_gender()
        desc = random_value.random_mixed_string(100)
        p.edit_patient_info_effective(name,birthday,phone,gender,desc)
        res = p.select_all_patients(name,phone,gender,False)
        p.select_all_patients()
        assert res == 1, f"修改患者信息失败，并未查询到修改后的患者信息，患者基本信息为{name,phone,gender}"

    def test_delete_patient(self,driver):
        p = driver
        res = p.delete_patient()
        assert res !=0,f"患者删除失败，实际查询的患者数量为{res}"

    @pytest.mark.parametrize('number', [10,20,50,100]) # 单个参数的多数据测试
    def test_page_show_patient(self,driver,number):
        """ 查询单页显示指定患者数量 """
        p = driver
        res = p.select_page_show_patients('table_count', number)
        assert res == number,f"查询单页显示指定患者数量失败,需要查询数目为：{number},实际查询的值为{res}"


    @pytest.mark.parametrize('number', [10,20,50,100])
    def test_page_show_patient(self,driver,number):
        """ 查询单页显示指定设计数量 """
        p = driver
        res = p.select_page_show_patients('des_count', number)
        assert res == number,f"查询单页显示指定设计数量失败,需要查询数目为：{number},实际查询的值为{res}"

    def test_select_patient_precise(self,driver):
        """ 精确查找 """
        p = driver
        random_value = RandomValue()
        name = random_value.random_mixed_string(10)
        birthday = random_value.random_birthday()
        phone = random_value.random_phone_number()
        gender = random_value.random_between_gender()
        desc = random_value.random_mixed_string(140)
        p.create_patient_effective(name,birthday,phone,gender,desc)
        res = p.select_all_patients(name, phone, gender)
        assert res == 1,f"精确查询失败，实际查询到的条数为{res}"

    @pytest.mark.parametrize('name,phone,gender', [('s','1','男')]) # 多个参数的多数据测试
    def test_select_patient_like(self,driver,name,phone,gender):
        """ 模糊查找 """
        p = driver
        res = p.select_all_patients(name,phone,gender)
        assert res > 1,f"模糊查询失败，实际查询到的数据为：{res}"
```

### Allure

官网：[Allure Report — Open-source HTML test automation report tool](https://allurereport.org/)

```txt
cmd执行：
	1、pytest xxx/test*.py --alluredir report/xml     --> 运行测试      report/xml --> 中间文件（json）的保存目录
	2、allure serve report/xml                             --> 生成在线报告      传递json原始数据文件
	3、allure generate report/xml -o report/html --clean   --> 生成离线报告  
相关参数：
        @allure.fixture("xxxx")     --> 标注主要功能模块
        @allure.story("XXX")        --> 子目录  --> 用例名称
        @allure.severity("")        --> 重要级别              
        @allure.step("")            --> 步骤
        severity: Blocker(中断，无响应)、Critical(功能点缺失)、Normal(普通缺陷,计算错误)、Minor(次要，UI界面错误)、Trivial(轻微，无提示)
```

![allure-164670761828930](assets/allure-164670761828930.png)

![image-20220316105423873](assets/image-20220316105423873.png)
