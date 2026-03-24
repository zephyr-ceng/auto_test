import time

import allure
import pytest

from core.browser_manager import BrowserManager
from pages.baidu_page import BaiduPage
from utils.logger import Logger


@pytest.fixture(scope="class")
def bm_and_logger():
    """Start browser and provide (page, logger); close browser in teardown."""
    log = Logger("baidu_test")
    bm = BrowserManager(browser_type="chromium", headless=False, logger=log)
    # page = bm.start()
    page = bm.new_page()
    yield page, log
    bm.close()


class TestBaiduSearch:
    @allure.feature("百度搜索测试")
    @allure.story("搜索指定字符串")
    @pytest.mark.parametrize("query", ["selenium"])
    def test_search_text(self, bm_and_logger, query):
        """Search query on Baidu and assert result count > 0."""
        allure.dynamic.title(f"搜索字符串{query}")
        page, log = bm_and_logger
        bp = BaiduPage(page, logger=log)

        page.goto("https://www.baidu.com")
        count = bp.search_text(query)
        time.sleep(2)

        assert count > 0
