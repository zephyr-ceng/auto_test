import pytest

from core.browser_manager import BrowserManager
from pages.login_page import LoginPage
from utils.csv_manager import CSVManager
from utils.logger import Logger


def _is_false_flag(value) -> bool:
    """兼容 CSV 中布尔字段为字符串的场景。"""
    return str(value).strip().lower() in {"false", "0", "no", "n", "否"}


def _load_invalid_cases():
    cases = []
    for case in CSVManager("login_test_data.csv").read_csv():
        if not _is_false_flag(case.get("是否有效", "")):
            continue
        # 关键步骤：空单元格统一成空字符串，避免 None 导致输入异常
        case["账号"] = str(case.get("账号", "") or "")
        case["密码"] = str(case.get("密码", "") or "")
        case["预期结果"] = str(case.get("预期结果", "") or "").replace(";", "\n")
        cases.append(case)
    return cases


@pytest.fixture(scope="session")
def login_page():
    log = Logger("login_test")
    manager = BrowserManager(browser_type="chromium", headless=False, logger=log)
    page = manager.start()
    login = LoginPage(page, logger=log)
    yield login
    manager.close()


@pytest.mark.parametrize("case", [case for case in CSVManager("login_test_data.csv").read_csv() if case['是否有效']=='False'])
def test_login_invalid(login_page, case):
    """Invalid login inputs should map to expected error text."""
    user = case["账号"]
    password = case["密码"]
    message = login_page.login_account(user, password)
    message = message.replace('\r\n', '').replace('\n', '').strip()
    assert message == case["预期结果"], f"结果不相符，实际值{message} 不等于 预期值 {case['预期结果']},"
