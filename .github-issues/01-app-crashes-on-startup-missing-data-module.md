### 描述

应用启动时立即崩溃，因为 `app.py` 尝试导入 `from data import DataStore`，但项目中不存在 `data.py` 文件。

### 复现步骤

1. 克隆仓库
2. 安装依赖（Flask）
3. 运行 `python app.py`

### 期望行为

应用应该正常启动，DataStore 模块应该存在并提供文章、评论、作者等数据的存储和检索功能。

### 实际行为

应用抛出 `ModuleNotFoundError: No module named 'data'` 并立即退出，无法提供任何页面服务。
