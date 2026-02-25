## 这是一个自动化测试DEMO

```py
demo
├─ config
│  └─ config.ini   # 系统配置含远程、目录等配置
├─ data
│  ├─ data
│  │  └─ test_patients.csv # 测试数据
│  ├─ locators             # 定位的元素集
│  └─ node                  # 笔记
├─ logs                     # 日志及截图
│  ├─ log
│  │  └─ run.log
│  └─ screenshots
├─ pages                    # 实际测试页面
├─ readme.md                
├─ tests                    # 对应每个Page
└─ utils                    # 基本工具
   ├─ base
   │  ├─ base_page.py
   │  ├─ element.py
   │  ├─ locator_manager.py
   │  └─ wait.py
   └─ tool
      ├─ cookie_manager.py
      ├─ csv_manager.py
      ├─ driver_manager.py
      ├─ logger_manager.py
      ├─ path_manager.py
      └─ randomVal_manager.py
```