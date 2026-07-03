# Selenium Demo 自动化测试项目

这是一个基于 Selenium + Pytest + Page Object Model 的 Web UI 自动化测试示例项目。项目当前使用本地 Chrome 浏览器访问被测网站，并通过页面对象、外部定位器、基础操作封装和日志工具组织测试代码。

## 项目结构

```text
6.selenium_demo/
  config/
    config.ini                  # 项目路径、webdriver、环境等配置
  data/
    data/
      test_patients.csv         # 示例测试数据
    locators/
      saucedemo_login.yaml      # SauceDemo 登录页元素定位器
  logs/
    log/                        # 日志文件输出目录
    screenshots/                # 失败截图输出目录
  pages/
    saucedemo_login_page.py     # SauceDemo 登录页 Page Object
  tests/
    test_saucedemo_login.py     # Pytest 登录测试用例
  utils/
    base/
      base_page.py              # 页面基础能力封装
      element.py                # 元素操作封装
      locator_manager.py        # yaml/json 定位器加载器
      wait.py                   # 显式等待封装
    tool/
      driver_manager.py         # 远程/本地 WebDriver 管理
      logger_manager.py         # 日志工具
      path_manager.py           # 配置路径工具
      cookie_manager.py         # Cookie 读写工具
      csv_manager.py            # CSV 测试数据工具
      randomVal_manager.py      # 随机测试数据工具
```

## 架构说明

项目采用 Page Object 分层：

```text
pytest 测试用例
  -> pages 页面对象
    -> utils/base 基础页面与元素操作
      -> Selenium WebDriver
```

定位器不直接写在测试用例中，而是放在 `data/locators/*.yaml` 或 `*.json` 中，由 `LocatorManager` 统一加载。页面对象只负责页面行为封装，测试用例负责传入数据和断言结果。

## 当前测试场景

当前已实现 SauceDemo 登录成功场景：

- 访问地址：`https://www.saucedemo.com/`
- 用户名：`standard_user`
- 密码：`secret_sauce`
- 期望跳转地址：`https://www.saucedemo.com/inventory.html`

账号和密码通过 `pytest.mark.parametrize` 参数化传入。

## 环境依赖

建议使用 Python 3.10+，并安装以下依赖：

```powershell
py -m pip install pytest selenium pyyaml requests
```

本地运行需要安装 Chrome 浏览器。Selenium 4 会优先通过 Selenium Manager 自动管理匹配的 ChromeDriver。

## 运行测试

在项目目录执行：

```powershell
cd D:\ubuntu\AutoTest\6.selenium_demo
py -m pytest tests\test_saucedemo_login.py -q
```

运行成功示例：

```text
1 passed
```

## 扩展新用例

新增页面测试时建议按以下步骤组织：

1. 在 `data/locators/` 中新增页面定位器文件。
2. 在 `pages/` 中新增对应 Page Object，继承 `BasePage`。
3. 在 `tests/` 中新增 pytest 测试用例。
4. 测试数据优先通过 pytest 参数化或 `data/data/` 下的数据文件传入。
