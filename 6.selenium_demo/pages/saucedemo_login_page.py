from utils.base.base_page import BasePage


class SauceDemoLoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    def __init__(self, driver, logger_name="run"):
        super().__init__(driver, page_name="saucedemo_login", logger_name=logger_name)

    def open(self):
        self.open_url(self.URL)

    def login(self, username, password):
        self.input_text(self.locators["username_input"], username)
        self.input_text(self.locators["password_input"], password)
        self.click(self.locators["login_button"])
