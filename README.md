# AutoTest

这是一个自动化测试学习与实践仓库，内容覆盖 Python 基础练习、unittest/pytest、Selenium、TagUI、Playwright、Allure 报告、Jenkins 集成以及测试工具笔记等。

## 目录说明

```text
AutoTest
├─ 1.language base and practice
│  ├─ 1.practice_base language and module  # Python 基础语法与常用模块练习
│  ├─ 2.practice_ATM                       # ATM 小项目练习
│  ├─ 3.practice_CS(client-seriver)         # client/server、FTP、下载等网络编程练习
│  ├─ Practice_exercises(500)              # 排序、二分、LeetCode 等算法练习
│  └─ 快捷键.txt                            # 常用快捷键记录
│
├─ 2.Framwork_unittest and pytest
│  ├─ unittest                             # unittest 基础用例与断言练习
│  ├─ pytest                               # pytest 用例、报告与插件实践
│  ├─ selenium                             # Selenium 基础操作、定位、日志、上传等练习
│  ├─ PO                                   # Page Object 模式示例
│  ├─ log                                  # 运行日志
│  └─ path_save.py                         # 路径辅助配置
│
├─ 3.Framwork_Practice-heima_toutiao
│  ├─ base                                 # Selenium/POM 基础封装
│  ├─ page                                 # 页面对象封装
│  ├─ scripts                              # pytest 测试脚本
│  ├─ data                                 # YAML 测试数据
│  ├─ tool                                 # 驱动、日志、YAML 读取等工具
│  ├─ image                                # 失败截图或测试图片
│  ├─ log                                  # 运行日志
│  └─ 说明.txt                             # 项目说明
│
├─ 4.TagUI_Test
│  ├─ tagUI                                # TagUI 脚本与流程文件
│  ├─ tests                                # 自动化测试用例
│  ├─ utils                                # 工具方法封装
│  ├─ data                                 # 测试数据
│  ├─ logs                                 # 日志输出
│  ├─ config.ini                           # 项目配置
│  ├─ env.yaml / environment.yml           # 环境依赖配置
│  ├─ tagui_local.js                       # TagUI 本地扩展脚本
│  └─ README.md                            # 子项目说明
│
├─ 5.Selenium_Test
│  ├─ pages                                # 页面对象与元素操作封装
│  ├─ tests                                # Selenium + pytest 测试用例
│  ├─ data                                 # CSV 等测试数据
│  ├─ config                               # YAML、cookies 等配置文件
│  ├─ utils                                # driver、logger、csv、cookie 等工具
│  ├─ logs                                 # 日志与截图
│  ├─ Note                                 # 问题记录和补充笔记
│  ├─ main.py                              # 项目入口示例
│  ├─ requirements.txt                     # Python 依赖
│  └─ README.md                            # 子项目目录说明
│
├─ 6.selenium_demo
│  ├─ pages                                # 页面对象
│  ├─ tests                                # 测试用例
│  ├─ data                                 # 测试数据与定位数据
│  ├─ config                               # 项目配置
│  ├─ utils                                # base 与 tool 两类公共封装
│  ├─ logs                                 # 日志与截图
│  └─ readme.md                            # demo 项目说明
│
├─ 7.playwright_Test
│  ├─ core                                 # Playwright 浏览器管理、pytest 钩子等基础能力
│  ├─ pages                                # Page Object 页面封装
│  ├─ tests                                # Playwright + pytest 测试用例
│  ├─ data                                 # YAML、CSV、DICOM 等测试数据
│  ├─ config                               # base_url 等环境配置
│  ├─ docs                                 # 业务需求与用例设计文档
│  ├─ utils                                # YAML/CSV/日志/随机数据等工具
│  ├─ logs                                 # 运行日志
│  ├─ reports                              # Allure 测试结果与 HTML 报告
│  ├─ 技巧                                  # Playwright 使用技巧与备考记录
│  ├─ run_tests.py                         # 执行测试并生成报告
│  ├─ pytest.ini                           # pytest 配置
│  ├─ pyproject.toml / requirements.txt    # Python 项目与依赖配置
│  ├─ Jenkinsfile / Dockerfile             # CI/CD 与容器化相关配置
│  └─ README.md                            # Playwright 子项目说明
│
├─ note
│  ├─ 1.工具                                # Git、HTTP、Fiddler、Postman、JMeter 等工具笔记
│  ├─ 2.PY笔记                              # Python 基础、模块、日志、数据分析等笔记
│  ├─ 3.自动化测试                           # Selenium、Playwright、Appium、TagUI、Jenkins 等笔记
│  ├─ 4.题库                                # 测试理论、数据库、网络、操作系统、编程知识等题库
│  └─ README.md                            # 笔记目录说明
│
├─ .gitignore                              # Git 忽略规则
└─ README.md                               # 当前文件
```

## 说明

- `1.language base and practice` 到 `3.Framwork_Practice-heima_toutiao` 更偏基础练习和早期自动化框架实践。
- `4.TagUI_Test`、`5.Selenium_Test`、`6.selenium_demo`、`7.playwright_Test` 是独立的自动化测试项目或 demo，可分别进入对应目录查看子项目说明。
- `note` 存放学习笔记、测试工具总结和面试题库，适合作为知识索引使用。
- `.idea`、`.venv`、`.pytest_cache`、`__pycache__`、`.playwright-cli` 等目录属于 IDE、虚拟环境或运行缓存，通常不作为项目结构重点说明。
