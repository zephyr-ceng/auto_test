
import yaml
from pathlib import Path
from typing import Optional, Any

from utils.logger import Logger


class YamlManager:
	"""YAML 工具类：负责读取/写入 YAML 文件，并在日志中记录操作与错误。"""

	def __init__(self, logger: Optional[Logger] = None):
		# 如果外部没有传入 logger，会创建一个名为 'yaml_manager' 的 Logger 实例
		self.logger = logger or Logger("yaml_manager")

	def read(self, file_path: str) -> Optional[Any]:
		"""读取 YAML 文件并返回解析后的对象。

		如果文件不存在或解析失败，会记录错误并返回 None。
		"""
		p = Path(file_path)
		try:
			if not p.exists():
				self.logger.error(f"YAML file not found: {p}")
				return None

			with p.open("r", encoding="utf-8") as f:
				data = yaml.safe_load(f)

			self.logger.info(f"Read YAML file: {p}")
			return data
		except Exception as e:
			self.logger.error(f"Failed to read YAML file {p}: {e}")
			return None

	def write(self, file_path: str, data: Any) -> bool:
		"""将数据写入 YAML 文件。

		返回 True 表示成功，失败时记录错误并返回 False。
		"""
		p = Path(file_path)
		try:
			p.parent.mkdir(parents=True, exist_ok=True)
			with p.open("w", encoding="utf-8") as f:
				yaml.safe_dump(data, f, allow_unicode=True)

			self.logger.info(f"Wrote YAML file: {p}")
			return True
		except Exception as e:
			self.logger.error(f"Failed to write YAML file {p}: {e}")
			return False


if __name__ == "__main__":
	# 简单自测：读取 config/config.yaml，并写入/读取一个临时 yaml
	ym = YamlManager()
	cfg = Path(__file__).resolve().parents[1] / "config" / "config.yaml"
	print("Reading config:", cfg)
	data = ym.read(str(cfg))
	print("config data:", data)

	tmp = Path(__file__).resolve().parents[1] / "testdata" / "tmp.yaml"
	print("Writing tmp yaml to:", tmp)
	ym.write(str(tmp), {"hello": "world", "from": "YamlManager"})
	read_back = ym.read(str(tmp))
	print("read back:", read_back)

