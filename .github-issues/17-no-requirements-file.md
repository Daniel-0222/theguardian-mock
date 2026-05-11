### 描述

整个项目没有 `requirements.txt` 或 `pyproject.toml` 文件来声明 Python 依赖包。虽然有 venv 目录，但新用户克隆仓库后无法知道需要安装哪些包。

### 复现步骤

1. 克隆仓库
2. 尝试查找依赖安装说明
3. 查找 requirements.txt 或 pyproject.toml

### 期望行为

项目根目录应该有 `requirements.txt`（至少包含 Flask）或 `pyproject.toml`，新用户可以通过 `pip install -r requirements.txt` 快速设置环境。

### 实际行为

没有依赖声明文件。用户只能通过阅读 import 语句或查看 venv 目录来猜测需要哪些依赖。
