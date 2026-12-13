# 第 2 周复盘（2026-12-14 ~ 2026-12-20）

## 本周目标

把“能写脚本”升级成“能写结构规范、环境可复现的项目”，产出命令行待办工具 v0.1。

## 实际完成

- 在 `week2-todo/` 下创建并激活 `.venv`，用 `pip freeze` 导出 `requirements.txt`。
- 把单文件脚本重构成 `todo/` 包：`models.py` / `storage.py` / `errors.py` / `logger.py`。
- 用 `dataclass` 定义 `Task`，字段：`id` / `title` / `done` / `created_at`。
- 用 `with open(..., encoding="utf-8")` + `json.load/dump` 实现 JSON 持久化，中文正常、带缩进。
- 用 `FileNotFoundError` / `json.JSONDecodeError` 处理文件不存在和文件损坏。
- 定义 `TodoError` 与 `TaskNotFoundError`，在顶层统一 `except TodoError`。
- 给所有公开函数加类型注解，用列表推导式筛选未完成任务。
- 配置 `logging`：控制台 INFO 以上，`logs/app.log` DEBUG 以上。
- 用 `argparse` 实现 `add / list / done / delete / -h` 子命令。
- 编写 README，包含运行步骤、功能说明、目录结构与数据格式。

## 验收对照

| 验收项 | 状态 | 说明 |
| --- | --- | --- |
| 四个子命令跑通且数据持久化 | 已完成 | 退出重开后数据仍在 |
| `-h` 输出可读 | 已完成 | 四个子命令都有中文 help |
| `logs/app.log` 有 DEBUG 日志 | 已完成 | `load_tasks` / `save_tasks` 都有 debug 输出 |
| 所有公开函数有类型注解 | 已完成 | `main.py` 与 `todo/*.py` |
| README 含运行步骤与功能说明 | 已完成 | 已改名为 `README.md` |
| 陌生人复现测试 | 已完成 | 2026-12-13 在 `D:\ai-roadmap-reproduce-test` 按 README clone → venv → pip install → run 通过 |
| 本周 commit ≥ 15 | 已完成 | 仓库累计 22 次提交，已满足数量要求 |
| 仓库有 `v0.1` 标签 | 已完成 | 已打 `v0.1` 并 push 到 GitHub |

## 踩坑记录

1. **main.py 位置放错**：一开始把 `main.py` 建在 `todo/` 里面，导致 `from todo.models import Task` 导入失败。正确位置是 `week2-todo/main.py`，和 `todo/` 同级。
2. **运行没有输出**：截图里 `python main.py` 和 `python -m main` 没有任何输出，是因为当时 `main.py` 还是空文件，后来写入代码后才正常。
3. **Pylance 提示启用类型检查**：因为代码里写了类型注解，这是正常提示；占位函数 `pass` 阶段的返回类型警告可以忽略。
4. **PowerShell 的 `&&`**：Windows PowerShell 5.1 不识别 `&&`，改成两行命令更稳。
5. **相对路径**：`data/tasks.json` 和 `logs/app.log` 用的是相对路径，必须在 `week2-todo/` 目录下运行。
6. **README 大小写**：Windows 不区分大小写，但 GitHub 上建议用 `README.md`。
7. **日志被忽略**：根目录 `.gitignore` 已有 `*.log`，所以 `logs/app.log` 不会提交，README 已同步说明。

## 还不熟的三个点

1. `python main.py` 与 `python -m main` 的差异：`__name__` 都是 `"__main__"`，但 `__spec__`、`__package__`、`sys.argv[0]` 不同。
2. `logging` 中 Handler / Formatter 的配置，以及 `if not logger.handlers` 防止重复添加 handler 的机制。
3. 自定义异常的继承链与捕获边界：`TaskNotFoundError` 属于 `TodoError`，而空标题的 `ValueError` 不被顶层 `except TodoError` 捕获。

## 下周（W3）三个待办

1. 检查 BIOS 虚拟化已开启，安装 VirtualBox + Ubuntu 24.04，并打快照 `clean-install`。
2. 配置共享文件夹与 SSH 远程登录，产出 `week3/day1-env.txt`。
3. 预习 Linux 目录结构与 vim，开始整理 `docs/linux-cheatsheet.md`。

## 备注

阶段 0 补遗中的 Python 高阶四件套（装饰器 / 生成器 / 上下文管理器 / 正则）、`uv`、`httpx` 尚未完成，按计划可穿插到 W3，或放到 W5 之后的第一个周日补。
