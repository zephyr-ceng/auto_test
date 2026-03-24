
# UI Automation Framework

该仓库用于存放基于 Python 的 UI 自动化框架骨架（页面对象模型 + pytest + Playwright/selenium 可扩展）。

## 项目目录架构

```
ui-automation-framework
│
├── config
│   └── config.yaml            # 环境/运行配置（测试环境、浏览器等）
│
├── core
│   ├── base_page.py           # 页面基类，封装常用操作/等待/断言封装
│   └── browser_manager.py     # 浏览器/驱动管理（启动/关闭/上下文管理）
│
├── pages
│   └── login_page.py          # 页面对象：登录页示例
│
├── tests
│   └── test_login.py          # pytest 测试用例示例
│
├── data
│   └── login_data.yaml        # 测试数据（也保留 `testdata/` 以兼容不同命名习惯）
│
├── testdata
│   └── README.md              # 可选的测试数据目录（与 data 同类用途）
│
├── utils
│   ├── logger.py              # 日志封装
│   └── yaml_reader.py         # YAML 配置/数据读取工具
│
├── reports                    # Allure 等测试报告输出目录
├── logs                       # 日志文件输出目录
├── screenshots                # 失败截图保存目录

├── conftest.py                # pytest 夹具（fixtures）、session/setup/teardown
├── pytest.ini                 # pytest 配置
├── requirements.txt           # 依赖清单
├── run_tests.py               # 便捷运行脚本（可选）
└── README.md
```

## 各目录/文件职责说明
- `config`：放置环境与运行配置（例如不同环境的 base_url、浏览器选项、超时时间）。
- `core`：框架核心实现（浏览器驱动管理、页面基类、通用操作、等待封装）。
- `pages`：页面对象（POM），一个页面对应一个类，封装页面元素定位和操作方法。
- `tests`：pytest 测试用例，按模块/功能组织，用例应尽量保持可读且小而明确。
- `data` / `testdata`：用例数据（YAML/JSON/CSV 等），便于与测试逻辑分离并支持参数化。
- `utils`：工具函数（日志、读取配置/数据、报告处理等）。
- `reports`：测试报告输出目录（例如 Allure 生成的报告文件）。
- `logs`：运行日志目录（保存每次运行的日志文件以便调试）。
- `screenshots`：当测试失败时保存截图以辅助定位问题。
- `conftest.py`：pytest 级别的 fixtures（例如浏览器会话、命令行参数、全局前置/后置）。
- `requirements.txt`：列出运行框架所需的 Python 包（如 pytest、playwright、selenium、allure-pytest 等）。

## 约定与建议
- 使用页面对象模型（POM）把定位与操作封装到 `pages/` 中，测试只关心业务流程。
- 测试数据放 `data/`，并尽量使用参数化（pytest.mark.parametrize 或 yaml-driven）。
- 在 `core` 中保持通用、无业务耦合的方法；页面特定逻辑放 `pages` 下。
- 将日志、截图写入 `logs/` 与 `screenshots/`，并把报告产物写入 `reports/`，便于 CI 收集。

## 下一步（可选）
1. 补充 `requirements.txt`（示例：pytest、playwright、allure-pytest、pyyaml 等）。
2. 填充 `conftest.py`：提供浏览器 fixture、命令行参数（--env、--browser）等。
3. 在 `core`/`pages`/`tests` 中添加基础实现与示例用例，并运行一次 pytest 验证。

若需要，我可以按上述下一步逐项实现并运行一次本地验证（在 Windows PowerShell 环境下）。





```
Playwright_demo
├─ config
│  └─ config.yaml
├─ core
│  ├─ base_page.py
│  ├─ browser_manager.py
│  └─ __pycache__
│     ├─ base_page.cpython-313.pyc
│     └─ browser_manager.cpython-313.pyc
├─ data
│  ├─ baidu_page.yaml
│  ├─ login_data.yaml
│  ├─ patients_data.yaml
│  └─ test_data
│     ├─ login_test_data.csv
│     └─ patients_test_date.csv
├─ logs
│  ├─ log
│  │  ├─ baidu_test.log
│  │  ├─ login_test.log
│  │  └─ patients_test.log
│  └─ screenshots
├─ pages
│  ├─ baidu_page.py
│  ├─ login_page.py
│  ├─ patients_page.py
│  └─ __pycache__
│     ├─ baidu_page.cpython-313.pyc
│     ├─ login_page.cpython-313.pyc
│     └─ patients_page.cpython-313.pyc
├─ README.md
├─reports
├─ run_tests.py
├─ tests
│  ├─ test_baidu_page.py
│  ├─ test_login_page.py
│  ├─ test_patients_page.py
├─ utils
│  ├─ csv_manager.py
│  ├─ logger.py
│  ├─ random_manager.py
│  ├─ yaml_reader.py

```