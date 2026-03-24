import allure
import pytest

from core.browser_manager import BrowserManager
from pages.patients_page import PatientsPage
from utils.csv_manager import CSVManager
from utils.logger import Logger
from utils.random_manager import RandomManager


def _prepare_patients_test_data() -> list[dict]:
    csv_manager = CSVManager("patients_test_date.csv")
    rows = csv_manager.read_csv()
    if rows:
        return rows

    random_manager = RandomManager()
    csv_manager.append_row(
        values=[1, False, "", "", "", "", "", "请填写患者姓名"],
        fieldnames=["序号", "是否有效", "姓名", "生日", "电话", "性别", "备注", "预期结果"],
    )
    data = [
        [2, False, "这是一个超过十字符的文本", "", "", "", "", "姓名最多输入10个字符"],
        [3, False, random_manager.random_chinese_name(), "", random_manager.random_common_chars(3), "", "", "手机号格式错误！"],
        [5, False, random_manager.random_chinese_name(), "", random_manager.random_digits(10), "", "", "手机号格式错误！"],
        [6, False, random_manager.random_chinese_name(), "", random_manager.random_digits(12), "", "", "手机号格式错误！"],
        [6, False, random_manager.random_chinese_name(), "", random_manager.random_phone(), "", random_manager.random_common_chars(151), "备注最多150字"],
        [7, True, random_manager.random_chinese_name(), "", random_manager.random_phone(), "", random_manager.random_common_chars(20), "patientID"],
    ]
    for row in data:
        csv_manager.append_row(values=row)

    return csv_manager.read_csv()


@pytest.fixture(scope="class")
def page():
    log = Logger("patients_test")
    manager = BrowserManager(browser_type="chromium", headless=False, logger=log)
    # browser_page = manager.start()
    browser_page = manager.new_page()
    patients = PatientsPage(browser_page, log)
    yield patients
    manager.close()


@allure.feature("Patients")
class TestPatientsPage:
    @allure.story("Create Patient Invalid")
    # @allure.title("Create patient with invalid input should show expected error")
    @pytest.mark.parametrize("case",[case for case in _prepare_patients_test_data() if case["是否有效"] == "False"])
    def test_create_patients_page(self, page, case):
        allure.dynamic.title(f"测试用例{case['序号']}--{case['预期结果']}")
        name = case["姓名"]
        birthday = case["生日"]
        phone = case["电话"]
        gender = case["性别"]
        desc = case["备注"]
        expected = case["预期结果"]
        message = page.create_patient(name, birthday, phone, gender, desc)
        assert message == expected, f"实际结果:{message} != 预期结果:{expected}"

    @allure.story("Create Patient Success")
    # @allure.title("Create patient successfully should stay on target page")
    @pytest.mark.parametrize("case",[case for case in _prepare_patients_test_data() if case["是否有效"] == "True"])
    def test_create_patient_success(self, page, case):
        allure.dynamic.title(f"测试用例{case['序号']}--{case['预期结果']}")
        name = case["姓名"]
        birthday = case["生日"]
        phone = case["电话"]
        gender = case["性别"]
        desc = case["备注"]
        expected = case["预期结果"]
        url = page.create_patient_success_and_get_url(name, birthday, phone, gender, desc)
        assert expected in url, f"当前url {url} 中没有包含字段: {expected}"
