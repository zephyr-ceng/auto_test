
# driver 的存放
from page.page_mp_login import PageMpLogin


class PageIn:
    def __init__(self, driver):
        self.driver = driver

    # 获取PageMpLogin对象
    def page_get_page_mp_login(self):
        return PageMpLogin(self.driver)
