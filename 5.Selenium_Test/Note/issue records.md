## issue records

### 数据包导入问题

1. 创建目录结构

   ```py
   """
   project_demo
   ├─ page
   │  ├─ base.py
   │  ├─ logger.py
   └─ tool
      └─ test.py
   """
   # base.py
   class base:
       def __init__(self):
           print("base class")
   
   
   # logger.py
   from base import base
   class logger:
       def __init__(self):
           print("logger class")
           
   # test.py
   from page.base import base
   from page.logger import logger
   
   if __name__ == "__main__":
       base()
   ```

2. 运行会报错

   ```
   Traceback (most recent call last):
     File "D:\ubuntu\finetool\project_demo\tool\test.py", line 2, in <module>
       from page.logger import logger
     File "D:\ubuntu\finetool\project_demo\page\logger.py", line 1, in <module>
       from base import base
   ModuleNotFoundError: No module named 'base'
   ```

3. 实际是因为python的寻包机制

   - 默认会在导入路径里面去找包
   - `test.py`会在page目录下找包，能够找到对应的 `base logger`
   - `logger.py`的导包为`from base import base`，会默认在根目录`project_demo`下找导入的包，所以报错：`logger.py: ModuleNotFoundError: No module named 'base'`

4. 修改方式：将`logger.py` 内的导包方式`from base import base` 修改为`from page.base import base`