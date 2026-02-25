import allure
import pytest
from get_logger import GetLogger




@allure.feature('test_module_01')
def test_case_01():
    """
    用例描述：Test case 01
    """
    assert 0 == 0


@allure.feature('test_module_02')
def test_case_02():
    """
    用例描述：Test case 02
    """
    log = GetLogger().get_logger()
    log.info("info")
    log.error("error")
    assert 0 == 0
    allure.attach.file("./image/img_error.png", attachment_type=allure.attachment_type.PNG)


if __name__ == '__main__':
    pytest.main(["-q", "test_case.py", '--alluredir', "./report/xml"])
