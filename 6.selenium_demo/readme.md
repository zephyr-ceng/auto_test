# Selenium Demo 自动化测试项目

这是一个基于 `Selenium`、`Pytest` 和 Page Object Model 的 Web UI 自动化测试示例项目。当前用例访问 [SauceDemo](https://www.saucedemo.com/)，使用本地 Chrome 浏览器以无头模式执行登录流程，并校验登录成功后跳转到商品列表页。

## 项目特点

- 使用 `uv` 管理 Python 环境和依赖。
- 项目内已适配 `.venv` 虚拟环境。
- 默认使用 Chrome 无头模式运行。
- 使用 Page Object Model 组织页面行为。
- 页面元素定位信息放在 `data/locators/` 下统一管理。
- `run_test.py` 使用简洁输出模式，不展示详细日志内容。
- Windows 可直接运行 `run_test.bat`，运行完成后窗口会保持打开，需要手动关闭。

## 项目结构

```text
6.selenium_demo/
  config/
    config.ini                  # 路径、浏览器、超时、无头模式等配置
  data/
    data/
      test_patients.csv         # 示例 CSV 测试数据
    locators/
      saucedemo_login.yaml      # SauceDemo 登录页元素定位
  pages/
    saucedemo_login_page.py     # SauceDemo 登录页 Page Object
    demo.py                     # 示例页面文件
  tests/
    test_saucedemo_login.py     # 登录成功场景测试用例
  utils/
    base/
      base_page.py              # 页面基础能力封装
      element.py                # 元素操作封装
      locator_manager.py        # YAML/JSON 定位器加载
      wait.py                   # 显式等待封装
    tool/
      driver_manager.py         # 本地/远程 WebDriver 管理
      logger_manager.py         # 日志工具
      path_manager.py           # 配置路径工具
      cookie_manager.py         # Cookie 工具
      csv_manager.py            # CSV 数据工具
      randomVal_manager.py      # 随机数据工具
  pyproject.toml                # uv/pytest/项目依赖配置
  requirements.txt              # pip 依赖列表
  run_test.py                   # Python 测试运行入口
  run_test.bat                  # Windows 一键运行入口
  uv.lock                       # uv 锁定文件
```

运行过程中可能生成以下本地目录：

```text
.venv/                         # 项目虚拟环境
.uv-cache/                     # uv 缓存目录
.uv-python/                    # uv 管理的 Python 解释器目录
.selenium-cache/               # Selenium Manager 浏览器/驱动缓存
logs/                          # 测试日志与截图输出
```

## 环境要求

- Windows
- `uv`
- Chrome 或可由 Selenium Manager 自动获取的 Chrome for Testing
- Python `>=3.10`

当前项目已按 Python `3.12` 环境验证通过。

## 安装依赖

进入项目目录：

```powershell
cd F:\dowload\project\auto_test\6.selenium_demo
```

使用 `uv` 同步环境：

```powershell
uv sync
```

如果当前机器没有系统 Python，也可以让 `uv` 安装项目使用的 Python：

```powershell
uv python install 3.12 --install-dir .uv-python --cache-dir .uv-cache --no-registry
uv sync --cache-dir .uv-cache --python .uv-python\cpython-3.12.13-windows-x86_64-none\python.exe
```

## 运行测试

推荐方式：

```powershell
uv run --cache-dir .uv-cache python run_test.py
```

也可以直接双击或执行：

```powershell
.\run_test.bat
```

`run_test.bat` 会：

- 切换到项目目录。
- 设置 `uv`、Python、Selenium Manager 的项目内缓存路径。
- 优先使用 `uv` 同步依赖。
- 运行 `run_test.py`。
- 测试结束后保持窗口打开，由使用者手动关闭。

## 当前测试场景

测试文件：

```text
tests/test_saucedemo_login.py
```

测试流程：

1. 打开 `https://www.saucedemo.com/`
2. 输入用户名 `standard_user`
3. 输入密码 `secret_sauce`
4. 点击登录按钮
5. 校验当前 URL 是否为 `https://www.saucedemo.com/inventory.html`

## 浏览器配置

浏览器配置位于：

```text
config/config.ini
```

当前默认配置：

```ini
[selenium]
browser = chrome
implicit_wait = 10
page_load_timeout = 30
headless = true
```

如需显示浏览器窗口，将 `headless` 改为：

```ini
headless = false
```

## 日志输出

`run_test.py` 当前使用简洁输出模式：

```text
-q --tb=short -rN --show-capture=no --disable-warnings
```

因此控制台只显示测试进度、通过/失败状态和简短错误信息，不展示详细日志内容。详细运行日志仍会写入 `logs/log/`。

## 常见问题

### Selenium Manager 无法获取 ChromeDriver

如果看到类似错误：

```text
Unable to obtain driver for chrome
```

通常表示 Selenium Manager 无法访问 Chrome for Testing 元数据或驱动下载源。请确认当前网络可以访问外部站点，或提前准备可用的 Chrome/ChromeDriver。

### pytest 出现 `.pytest_cache` 权限 warning

如果测试通过但出现 `.pytest_cache` 写入警告，一般不影响测试执行。可以忽略，或检查项目目录写入权限。

## 验证结果示例

成功运行时会看到类似输出：

```text
tests\test_saucedemo_login.py .                                          [100%]

1 passed
```
