# Playwright 远程设备执行测试指南

本文介绍如何实现“脚本在本地或 CI 端执行，浏览器在远程设备运行”的高并行、多节点测试架构。该模式类似 Selenium Hub/Grid，Playwright 原生通过 WebSocket 协议满足远程浏览器连接诉求。

---

## 一、环境安装与配置

### 1. 远程设备（Server 端 / 浏览器节点）

远程机器作为浏览器提供方，需要运行一个长连接的 Playwright 服务。

#### 步骤 1：安装环境

确保远程机器已安装 Python 或 Node.js。推荐使用 Docker 镜像，也可以直接通过命令行安装运行。

#### 步骤 2：启动远程 Hub 服务

在远程机器终端执行以下命令，暴露服务端口，例如 `3000`：

```bash
playwright run-server --port 3000 --host 0.0.0.0
```

> 注意：`--host 0.0.0.0` 必须添加，表示允许来自任意局域网或公网 IP 的客户端连接。启动后终端会提示：`Listening on ws://0.0.0.0:3000/`。

### 2. 本地设备（Client 端 / 测试脚本执行端）

本地机器采用 `uv` 进行环境管理。

#### 步骤 1：使用 uv 安装或更新 Playwright

```bash
# 使用 uv 锁定并添加特定版本的 playwright
uv add playwright==1.60.0

# 或者在已激活的虚拟环境中通过 uv pip 安装
uv pip install playwright==1.60.0
```

#### 步骤 2：同步安装浏览器二进制文件

```bash
uv run playwright install
```

---

## 二、项目配置与测试执行

为了保证代码与环境解耦，项目采用 `config.yaml` 统一调度地址池，并通过专用的 `BrowserManager` 统一分流。

### 1. 配置文件 `config/config.yaml`

在配置文件中录入是否启用远程连接、当前激活节点，以及远程 Hub 节点池。

```yaml
# 是否启用远程设备
# true: 连接远程 Hub
# false: 默认调用本地浏览器
use_remote: true

# 当前激活的远程节点名称
current_node: "node_dev"

# 本地运行配置，当 use_remote 为 false 时生效
headless: false

# 远程 Hub 节点地址池
# 支持配置多台设备，格式必须指定 ?browser=xxx
remote_devices:
  node_dev: "ws://192.168.58.128:3000/?browser=chromium"
  node_test_machine: "ws://192.168.58.130:3000/?browser=chromium"
```

### 2. 核心控制层 `browser_manager.py`

该实现移除了硬编码和配置文件的黑盒解析，改为由外部动态注入参数，支持有头/无头模式自动分流和生命周期闭环管理。

```python
from typing import Any, Dict, Optional
from playwright.sync_api import sync_playwright


class BrowserManager:
    """Playwright 浏览器管理器（同步 API 纯净版）。

    完全依赖外部入参决定执行模式：
    - 传入 remote_url 时，优先连接远程设备；
    - 未传入 remote_url 时，启动本地浏览器。
    """

    def __init__(
        self,
        browser_type: str = "chromium",
        headless: bool = False,
        logger: Optional[Any] = None,
        launch_options: Optional[Dict[str, Any]] = None,
        remote_url: Optional[str] = None,
    ):
        self.browser_type = browser_type
        self.headless = headless
        self.launch_options = launch_options or {}
        self.logger = logger
        self.remote_url = remote_url

        self._playwright = None
        self._browser = None
        self._context = None
        self._page = None

    def _log_and_print(self, message: str, level: str = "info"):
        """统一处理日志记录与终端打印。"""
        print(message)
        if self.logger:
            log_func = getattr(self.logger, level, self.logger.info)
            log_func(message)

    def start(self) -> Any:
        """根据 self.remote_url 是否有值，自动决定走远程连接还是本地启动。"""
        try:
            self._playwright = sync_playwright().start()
            browser_type = getattr(self._playwright, self.browser_type)

            if self.remote_url:
                self._log_and_print(f"[远程模式] 正在连接设备: {self.remote_url}")
                self._browser = browser_type.connect(self.remote_url)
            else:
                self._log_and_print(
                    f"[本地模式] 正在启动浏览器 (headless={self.headless})..."
                )
                opts = dict(headless=self.headless)
                opts.update(self.launch_options)
                self._browser = browser_type.launch(**opts)

            self._context = self._browser.new_context(
                viewport={"width": 1920, "height": 1080}
            )
            self._page = self._context.new_page()

            self._log_and_print(
                f"浏览器就绪，模式: {'远程' if self.remote_url else '本地'}"
            )
            return self._page

        except Exception as e:
            error_msg = f"浏览器启动失败: {e}"
            self._log_and_print(error_msg, level="error")
            raise

    def new_page(self) -> Any:
        """打开新页面。如果未启动，内部自动调用 start()。"""
        if not self._context:
            self.start()

        try:
            if not self._page or self._page.is_closed():
                self._page = self._context.new_page()
                self._log_and_print("Created new page")
            return self._page
        except Exception as e:
            self._log_and_print(f"Failed to create new page: {e}", "error")
            raise

    def get_page(self) -> Optional[Any]:
        return self._page

    def close(self) -> None:
        """优雅释放资源链。"""
        try:
            if self._page:
                try:
                    self._page.close()
                except Exception:
                    pass

            if self._context:
                try:
                    self._context.close()
                except Exception:
                    pass

            if self._browser:
                try:
                    self._browser.close()
                except Exception:
                    pass

            if self._playwright:
                try:
                    self._playwright.stop()
                except Exception:
                    pass

            self._log_and_print("\n浏览器及 Playwright 实例已安全关闭。")
        finally:
            self._page = None
            self._context = None
            self._browser = None
            self._playwright = None

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()
```

### 3. 测试脚手架接入示例（pytest 固件）

在 `conftest.py` 中显式读取 YAML 策略，并传入 `BrowserManager`。

```python
import pytest
import yaml

from browser_manager import BrowserManager
from utils.logger import Logger


@pytest.fixture(scope="class")
def page():
    logger = Logger("patients_test")

    # 1. 显式读取 yaml 配置文件
    with open("config/config.yaml", "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    # 2. 判断是否分流远程
    remote_url = None
    if config.get("use_remote", False):
        current_node = config.get("current_node", "node_dev")
        remote_url = config.get("remote_devices", {}).get(current_node)

    # 3. 实例化管理器
    manager = BrowserManager(
        browser_type="chromium",
        headless=config.get("headless", False),
        logger=logger,
        remote_url=remote_url,
    )

    browser_page = manager.new_page()
    yield browser_page
    manager.close()
```

---

## 三、核心注意事项与避坑指南

### 1. Playwright 核心报错：Version Mismatch（版本不一致）

**原因：** Playwright 严格限制客户端与远程长连接服务端的通信协议版本。如果远程 Hub 升级到了更高版本，本地脚本执行端会直接拒绝连接并抛出异常。

报错内容示例：

```text
Playwright version mismatch: server version: v1.60 - client version: v1.58
```

**解决方案：** 统一两端版本。若本地版本偏低，需要执行升级：

```bash
uv add playwright==1.60.0  # 对齐远程 Server 版本
uv run playwright install   # 刷新本地驱动
```

### 2. 无头模式概念界定（headless）

- `headless = False`：表示有头模式，会打开真实的浏览器可见界面，方便调试定位与肉眼观察效果。
- `headless = True`：表示无头模式，没有图形界面，完全在后台运行，适合 CI/CD 高效批量执行。

### 3. 网络拓扑与端口放行

远程地址不能使用 `127.0.0.1` 或 `0.0.0.0`。本地脚本必须填写远程机器在局域网或公网中的真实外部 IP，例如：

```text
ws://192.168.58.128:3000/?browser=chromium
```

远程服务器必须在安全组或防火墙中放行 `3000` 端口。Linux 下可执行：

```bash
sudo ufw allow 3000
```

否则，本地连接会报 `Connection Refused` 或连接超时。

### 4. 远程模式下的截图机制（screenshot）

远程连接成功后，所有业务页面截图仍会保存在脚本执行端，也就是本地机器。例如：

```python
page.screenshot(path="screenshot.png")
```

截图不会遗留在远程服务器上，这有利于测试报告（如 Allure）的生成和结果收集。
