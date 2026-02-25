from utils.logger import *
import json
from pathlib import Path
from datetime import datetime, timedelta
from utils.path_config import SavePath
class CookieManager:
    """ cookies 管理器 """
    folder = SavePath()
    COOKIE_FILE = folder.get_cookies_path().joinpath('cookies.json')
    EXPIRE_HOURS = 15  # 自定义有效期

    @classmethod
    def save_cookies(cls, cookies: dict):
        cls.COOKIE_FILE.parent.mkdir(parents=True, exist_ok=True)

        data = {
            "created_at": datetime.now().isoformat(),
            "cookies": cookies
        }
        try:
            with open(cls.COOKIE_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

        except Exception as e:
            error(f"打开文件失败{e}")
            raise

    @classmethod
    def load_cookies(cls):
        if not cls.COOKIE_FILE.exists():
            return None
        try:
            with open(cls.COOKIE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            error(f"打开文件失败{e}")

    @classmethod
    def is_valid(cls, data: dict):
        if not data:
            return False
        try:
            created_at = datetime.fromisoformat(data["created_at"])
            return datetime.now() - created_at < timedelta(hours=cls.EXPIRE_HOURS)
        except Exception:
            return False


if __name__ == "__main__":
    cookie_manager = CookieManager()
    data = cookie_manager.load_cookies()
    print(data["created_at"])
    print(data["cookies"])
    # print(cookies)