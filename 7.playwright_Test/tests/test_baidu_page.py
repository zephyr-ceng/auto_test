import pytest
import allure
import time
from utils.logger import Logger
from core.browser_manager import BrowserManager
from pages.baidu_page import BaiduPage


@pytest.fixture(scope="session")
def bm_and_logger():
    """启动浏览器并提供 (page, logger) - 在 teardown 时关闭浏览器。"""
    log = Logger("baidu_test")
    bm = BrowserManager(browser_type="chromium", headless=True, logger=log)
    page = bm.start()
    yield page, log
    bm.close()


class TestBaiduSearch:
    @allure.title("搜索指定文本， 搜索到的结果数量大于零")
    @pytest.mark.parametrize("query", ["selenium"])  # 可扩展为更多搜索词
    def test_search_text(self, bm_and_logger, query):
        """在 Baidu 上搜索给定 query 并断言结果数量大于 0。"""
        page, log = bm_and_logger
        bp = BaiduPage(page, logger=log)

        page.goto("https://www.baidu.com")
        count = bp.search_text(query)
        time.sleep(2)  # 等待结果稳定（可优化为更智能的等待）

        # 最终断言：结果数量应大于 0
        assert count > 0
