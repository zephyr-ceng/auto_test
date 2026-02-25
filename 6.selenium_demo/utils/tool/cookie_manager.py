import json
from pathlib import Path
from utils.tool.logger_manager import SimpleLogger
from datetime import datetime, timedelta
from utils.tool.path_manager import SavePath


class CookieManager:
    """ cookies 管理器 """

    def __init__(self,log_name):
        folder = SavePath()
        self.logger = SimpleLogger(log_name)
        self.COOKIE_FILE = folder.get_config_path()/'cookies.json'
        self.EXPIRE_HOURS = 15  # 自定义有效期

    def save_cookies(self, cookies: dict):
        self.COOKIE_FILE.parent.mkdir(parents=True, exist_ok=True)

        data = {
            "created_at": datetime.now().isoformat(),
            "cookies": cookies
        }
        try:
            with open(self.COOKIE_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

        except Exception as e:
            self.logger.error(f"打开文件失败{e}")
            raise

    def load_cookies(self):
        if not self.COOKIE_FILE.exists():
            return None
        try:
            with open(self.COOKIE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            self.logger.error(f"打开文件失败{e}")

    def is_valid(self, data: dict):
        if not data:
            return False
        try:
            created_at = datetime.fromisoformat(data["created_at"])
            return datetime.now() - created_at < timedelta(hours=self.EXPIRE_HOURS)
        except Exception:
            return False


if __name__ == "__main__":
    cookie_manager = CookieManager('cookie_read')
    data = cookie_manager.load_cookies()
    print(data["created_at"])
    print(data["cookies"])
    # print(cookies)