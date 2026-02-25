import re

import pytest
from utils.driver_manager import DriverManager
from utils.logger import *
from utils.path_config import SavePath
from pages.finetool_patient import Patient
from utils.csv_manager import PatientTestData
from utils.cookie_manager import CookieManager
from pages.finetool_login import Login

@pytest.fixture(scope="session")
def driver():
    """ 获取driver实例 """
    folder = SavePath()
    ip = folder.get('environment', 'ip')
    port = folder.get('environment', 'port')
    retry = folder.get('environment', 'retry')
    print(ip,port,retry)
    client = DriverManager(ip,port,int(retry)) # 实例化
    try:
        if client.connect_with_retry():
            print("driver获取")
            yield client.get_driver()
        else:
            pytest.skip("无法连接远程服务器")
    finally:
        client.close()

class TestPatient:
    """新建患者表单测试 - 只包含一个测试用例"""
    @pytest.fixture(scope="session")
    def login_session(self,driver):
        """ 获取cookie """
        data = CookieManager.load_cookies()
        if data and CookieManager.is_valid(data['created_at']):
            cookies_list = data.get('cookies', [])
            return cookies_list
        else:
            cookies_data = Login(driver).login('https://x.finetool.cn/login','admin','ft@202503')
            if isinstance(cookies_data, dict) and 'cookies' in cookies_data:
                return cookies_data['cookies']  # 提取列表
            return cookies_data  # 如果已经是列表，直接返回

    @pytest.fixture(scope="function")
    def setup_driver(self,driver,login_session):
        """测试前置：初始化浏览器"""
        info("开始测试")
        print("开始测试")
        try:
            driver.get('https://x.finetool.cn/surgicalDesignList')
            driver.delete_all_cookies()
            for cookie in login_session:
                try:
                    # 确保cookie是字典格式
                    if isinstance(cookie, dict) and "name" in cookie and "value" in cookie:
                        cookie_to_add = {
                            "name": cookie["name"],
                            "value": cookie["value"],
                            "path": cookie.get("path", "/"),
                            # 如果 domain 和当前页面一致，可以不设置 domain
                            # "domain": cookie.get("domain", ".finetool.cn"),
                            "secure": cookie.get("secure", False),
                            "httpOnly": cookie.get("httpOnly", False)
                        }
                        driver.add_cookie(cookie_to_add)
                        print(f"添加 cookie: {cookie.get('name')}")
                except Exception as e:
                    print(f"添加cookie {cookie.get('name')} 失败: {str(e)}")
            driver.refresh()

            yield Patient(driver)
        except Exception as e:
            raise e
        info("测试结束")
        print("测试结束")

    @pytest.mark.page('新建患者表单-有效测试用例')
    @pytest.mark.parametrize('case',  [case for case in PatientTestData().read_to_csv('test_patients.csv') if case['用例类型'] == '有效用例'])
    def test_create_patient_valid(self,setup_driver,case):
        """ 新建手术设计 - 有效用例 """
        page_patient = setup_driver
        page_patient.sleep(1)
        try:
            page_patient.click_create()  # 点击新建
            page_patient.sleep(0.5)
            page_patient.create_patient(case['姓名'], case['生日'], case['性别'], case['电话'],
                                        case['备注'])
            page_patient.sleep(0.5)
            page_patient.click_confirm() # 点击确认
            page_patient.sleep(0.5)
            create_info = page_patient.get_alert_info() # 获取弹窗提示信息
            current_url = page_patient.get_current_url() # 获取当前URL
            # page_patient.back()
            page_patient.back_to_home()
            page_patient.sleep(1)
            assert 'patientID' in current_url, f"URL中未包含patientID: {current_url}"
            assert create_info == case['预期结果'], f"提示信息不匹配，预期：{case['预期结果']}，实际：{create_info}"
        except Exception as e:
            page_patient.take_screenshot()
            error(f"[ERROR] 发生错误：{e}")
            raise # 最后需要抛出raise信息

    @pytest.mark.page('新建患者表单-无效测试用例')
    @pytest.mark.parametrize('case',  [case for case in PatientTestData().read_to_csv() if case['用例类型'] == '无效用例'])
    def test_create_patient_invalid(self,setup_driver,case):
        """ 新建手术设计 - 无效用例 """
        page_patient = setup_driver
        page_patient.sleep(1)
        try:
            page_patient.click_create()  # 点击新建
            page_patient.sleep(0.5)
            page_patient.create_patient(case['姓名'], case['生日'], case['性别'], case['电话'],
                                        case['备注'])
            page_patient.sleep(0.5)
            page_patient.click_confirm() # 点击确认
            page_patient.sleep(1)

            # 姓名、生日、性别、电话为空
            if case['姓名'] == '':
                text = page_patient.find_name_help()
                print(f"预期结果：{case['预期结果']},实际结果：{text}")
                assert text == case['预期结果'],f"测试姓名为空失败，预期结果：{case['预期结果']},实际结果：{text}"
            elif case['生日'] == '':
                text = page_patient.find_birth_help()
                print(f"预期结果：{case['预期结果']},实际结果：{text}")
                assert text == case['预期结果'],f"测试生日为空失败，预期结果：{case['预期结果']},实际结果：{text}"
            elif case['性别'] == '':
                text = page_patient.find_gender_help()
                print(f"预期结果：{case['预期结果']},实际结果：{text}")
                assert text == case['预期结果'],f"测试性别为空失败，预期结果：{case['预期结果']},实际结果：{text}"
            elif case['电话'] == '':
                text = page_patient.find_telephone_help()
                print(f"预期结果：{case['预期结果']},实际结果：{text}")
                assert text == case['预期结果'],f"测试电话号为空失败，预期结果：{case['预期结果']},实际结果：{text}"

            # 姓名长度大于10
            elif len(case['姓名']) > 10:
                text = page_patient.find_name_help()
                print(f"预期结果：{case['预期结果']},实际结果：{text}")
                assert text == case['预期结果'],f"测试姓名字符限制失败，预期结果：{case['预期结果']},实际结果：{text}"

            # 电话格式判定
            elif not bool(re.match(r"^1[3-9]\d{9}$",case['电话'])):
                text = page_patient.find_telephone_help()
                print(f"预期结果：{case['预期结果']},实际结果：{text}")
                assert text == case['预期结果'],f"测试电话格式失败，预期结果：{case['预期结果']},实际结果：{text}"

            # 备注字符长度大于100
            elif len(case['备注']) > 100:
                text = page_patient.find_remark_help()
                print(f"预期结果：{case['预期结果']},实际结果：{text}")
                assert text == case['预期结果'],f"测试备注限制100字符失败，预期结果：{case['预期结果']},实际结果：{text}"
            else:
                info(f"发生未知错误，用例不在上述内容之内; {case['姓名'], case['生日'], case['性别'], case['电话'],
                                        case['备注']}")
        except AssertionError as e:
            page_patient.take_screenshot()
            raise

        except Exception as e:
            # page_patient.take_screenshot()
            error(f"[ERROR] 发生错误：{e}")
            raise

    # TODO: 获取指定患者信息
    def test_find_specified_patient(self,setup_driver,name='',telephone='',gender=''):
        page_patient = setup_driver
        print(page_patient.select_patient(name,telephone,gender))
