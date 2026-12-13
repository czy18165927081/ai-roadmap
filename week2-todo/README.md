# todo — 命令行任务管理器

一个用 Python 标准库实现的极简 todo 工具，支持添加、查看、完成和删除任务，并通过 JSON 文件持久化保存数据。项目同时演示了类型注解、自定义异常、日志配置、`argparse` 子命令，以及装饰器 / 生成器 / 上下文管理器 / 正则等高阶语法实践。

## 功能说明

- **添加任务**：`add "标题"`，标题不能为空
- **列出未完成任务**：`list`，只显示未完成的任务
- **完成任务**：`done <id>`，将指定 id 的任务标记为完成
- **删除任务**：`delete <id>`，删除指定 id 的任务
- **数据持久化**：所有操作都会写回 `data/tasks.json`，程序退出后数据不丢失
- **日志**：
  - 控制台只输出 INFO 及以上级别
  - `logs/app.log` 记录 DEBUG 及以上级别
  - 日志格式包含：时间、级别、模块名、消息
- **异常处理**：
  - 任务不存在时抛出自定义异常 `TaskNotFoundError`
  - 空标题会抛出 `ValueError`
  - 两类错误都会被统一捕获并输出友好提示，不会出现 Traceback
- **类型注解**：`todo/` 下所有公开函数都有参数与返回值类型注解
- **高阶语法实践**：`@timer` 装饰器把函数耗时写入 DEBUG 日志；自定义 `FileLogContext` 把每次命令的 `SUCCESS` / `FAILED` 追加到 `logs/operations.log`；生成器 `iter_tasks()` 惰性遍历任务；`re.sub` 归一化标题中的连续空白

## 目录结构

```text
week2-todo/
├── main.py               # 命令行入口与业务逻辑
├── README.md             # 本文档
├── requirements.txt      # 当前环境的依赖快照
├── data/
│   └── tasks.json        # 任务数据文件
├── logs/
│   ├── app.log           # DEBUG 运行日志（被忽略）
│   └── operations.log    # 命令操作日志（被忽略）
└── todo/
    ├── __init__.py
    ├── advanced.py       # 装饰器 / 上下文管理器 / 生成器 / 正则
    ├── errors.py         # 自定义异常
    ├── logger.py         # 日志配置
    ├── models.py         # Task 数据模型
    └── storage.py        # 读写 tasks.json
```

## 环境要求

- Python 3.8 或更高版本
- 项目本身只使用 Python 标准库；`requirements.txt` 是当前虚拟环境的依赖快照

## 安装与运行

请**始终在项目根目录 `week2-todo/` 下运行命令**，因为数据和日志使用相对路径。

### 1. 进入项目目录

```bash
cd D:\ai-roadmap\week2-todo
```

### 2. 创建并激活虚拟环境（首次）

Windows PowerShell：

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 查看帮助

```bash
python main.py -h
```

## 命令用法

| 命令 | 作用 | 示例 |
| --- | --- | --- |
| `add <标题>` | 添加一条新任务 | `python main.py add "买牛奶"` |
| `list` | 列出所有未完成任务 | `python main.py list` |
| `done <id>` | 将指定 id 的任务标记为完成 | `python main.py done 1` |
| `delete <id>` | 删除指定 id 的任务 | `python main.py delete 1` |
| `-h` | 查看帮助 | `python main.py -h` |

## 使用示例

```bash
# 添加两条任务
python main.py add "买牛奶"
python main.py add "写周报"

# 查看未完成任务
python main.py list

# 把 id 为 1 的任务标记为完成
python main.py done 1

# 再查看，此时只剩下 id 为 2 的任务
python main.py list

# 删除 id 为 2 的任务
python main.py delete 2
```

添加空标题会看到友好错误提示：

```text
输入错误：标题不能为空
```

操作不存在的任务 id 会看到：

```text
操作失败：任务 999 不存在
```

## 数据文件

任务保存在 `data/tasks.json`，格式如下：

```json
[
  {
    "id": 1,
    "title": "买牛奶",
    "done": false,
    "created_at": "2026-12-11T11:30:00.123456"
  }
]
```

说明：

- `id`：任务唯一编号，新增时自动分配
- `title`：任务标题
- `done`：是否完成
- `created_at`：创建时间，ISO 格式字符串

每次操作都会调用 `save_tasks()` 写回该文件，且写入时：

- 使用 `ensure_ascii=False`，中文不会被转义成 `\uXXXX`
- 使用 `indent=2`，文件带缩进，便于阅读
- `data/` 目录不存在时会自动创建

## 日志说明

日志由 `todo/logger.py` 配置：

- 控制台：`INFO` 及以上
- 文件 `logs/app.log`：`DEBUG` 及以上
- 文件 `logs/operations.log`：每次命令的 `SUCCESS` / `FAILED` 记录，由自定义上下文管理器追加写入
- 格式示例：

```text
2026-12-11 11:30:00,123 [INFO] main: 添加成功：[1] 买牛奶
2026-12-11 11:30:00,456 [DEBUG] storage: load_tasks 读取到 1 条任务
```

操作日志示例：

```text
2026-12-13T10:40:00 | add | SUCCESS
```

如果想确认 DEBUG 日志是否写入，可以执行任意命令后打开 `logs/app.log` 查看；操作记录则写入 `logs/operations.log`。

## 注意事项

- 必须在 `week2-todo/` 目录下运行 `python main.py`，否则相对路径 `data/tasks.json` 和 `logs/app.log` 会指向错误位置。
- `.venv/` 已在 `.gitignore` 中忽略，不会被提交。
- `data/` 会随代码一起提交；`logs/app.log` 和 `logs/operations.log` 已被根目录 `.gitignore` 中的 `*.log` 忽略，不会提交。
