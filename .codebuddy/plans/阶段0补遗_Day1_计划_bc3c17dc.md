---
name: 阶段0补遗 Day1 计划
overview: 先补阶段0补遗的第一天：学习 Python 高阶四件套（装饰器、生成器/迭代器、上下文管理器、正则 re），并把 @timer 装饰器与自定义日志上下文管理器应用到 week2-todo 项目；uv 与 httpx 留到后续单独天数，W3 在所有补遗完成后再按天推进。
todos:
  - id: implement-advanced
    content: 新建 todo/advanced.py，实现四件套工具函数
    status: completed
  - id: integrate-main
    content: 接入 main.py 的计时装饰器与操作日志
    status: completed
    dependencies:
      - implement-advanced
  - id: document-regex
    content: 在 docs/py_study.md 补充正则 re 速查
    status: completed
  - id: update-readme
    content: 更新 README.md 目录结构与功能说明
    status: completed
    dependencies:
      - implement-advanced
      - integrate-main
  - id: verify-day1
    content: 运行 CLI 验收命令并检查两类日志
    status: completed
    dependencies:
      - integrate-main
      - document-regex
      - update-readme
  - id: commit-day1
    content: 提交 Day1 改动并推送到 origin/master
    status: completed
    dependencies:
      - verify-day1
---

## 用户要求
用户希望按天推进后续学习，不要一次性展开整周。已确认先补齐阶段 0 补遗，再进入 W3；本次只生成补遗 Day1 计划，不展开 W3 D1。补遗 Day2 的 uv 与补遗 Day3 的 httpx 后续分别单独生成计划。

## 产品概述
补遗 Day1 聚焦 Python 高阶四件套：装饰器、生成器/迭代器、上下文管理器、正则 re。学习成果要落到现有 `week2-todo` 命令行待办工具中，让笔记中的概念变成可运行、可验证的工程代码。

## 核心功能
- 新增并实现一个 `timer` 装饰器，用 `functools.wraps` 保留函数元信息，用 `time.perf_counter` 统计耗时，并写入现有 DEBUG 日志。
- 新增一个自定义上下文管理器，实现 `__enter__` / `__exit__`，在命令执行结束后向 `logs/operations.log` 追加成功或失败记录。
- 用生成器函数提供一个惰性遍历任务的迭代器，并在 `list_tasks()` 中使用。
- 用 `re.sub` 归一化任务标题：去除首尾空白并压缩连续空白，空标题仍抛出 `ValueError`。
- 更新 Python 学习笔记与项目 README，使当天学习成果可被复盘和验证。
- 运行 CLI 手动验收，确认旧功能不回归，两类日志都能生成，然后提交改动。

## 当日边界
- 本计划只覆盖阶段 0 补遗 Day1。
- 不安装 uv，不引入 httpx，不开始 W3 的 VirtualBox / Ubuntu 任务。
- 不移动已有 `v0.1` 标签，不改变 W2 已完成交付物。


## 技术栈选择
- 语言：Python 3.8+
- 项目：`d:/ai-roadmap/week2-todo/`
- 依赖：全部使用标准库，涉及 `functools`、`time`、`re`、`pathlib`、`typing`、`types`
- 日志：复用现有 `todo/logger.py` 的 `logger`
- 数据：继续使用 `data/tasks.json` 与现有 JSON 读写逻辑
- 版本控制：Git 仓库 `d:/ai-roadmap`，当前分支 `master`

## 实现方案
采用“一个高阶工具模块 + 最小入口接入”的方式：新增 `todo/advanced.py` 集中放四件套的实践工具，避免把通用能力散落到多个业务文件；在 `main.py` 中最小范围接入，保持现有 argparse 子命令、异常处理和 JSON 持久化不变。

关键决策：
- 自定义上下文管理器用类实现 `__enter__` / `__exit__`，不用 `contextlib.contextmanager`，因为学习计划的验收点是“自定义上下文管理器”，类实现更直观。
- `timer` 使用 `logger.debug` 而不是 `print`，避免污染控制台，同时复用 `logs/app.log` 的 DEBUG 能力。
- 操作日志单独写入 `logs/operations.log`，与现有 `logs/app.log` 分离，便于观察上下文管理器效果；`.gitignore` 已有 `*.log`，不会产生待提交垃圾。
- 生成器只用于列表输出遍历，不替换 W2 已完成的列表推导式逻辑，避免破坏既有验收记录。
- 正则只用于标题归一化，不扩展复杂搜索功能，保持 YAGNI。

## 性能与可靠性
- CLI 数据量很小，`timer` 的 `perf_counter` 开销可忽略。
- 生成器惰性遍历避免额外中间列表，时间复杂度仍为 O(n)。
- `re.sub(r"\s+", " ", title).strip()` 为线性扫描，性能足够。
- 上下文管理器使用追加模式写日志，不覆盖历史记录；`__exit__` 返回 `False`，确保异常继续传给现有 `except TodoError` / `except ValueError`。
- 不改变现有函数签名语义，不迁移 `data/tasks.json`，风险范围较小。

## 实施注意
- 所有文件读写继续使用 `encoding="utf-8"`。
- 新日志代码优先使用 logging 的惰性格式化写法，如 `logger.debug("任务数：%s", count)`。
- 不要在 `logs/` 下手动提交 `.log` 文件；提交的是代码和文档。
- `main.py` 中 `with FileLogContext(...)` 应包住真正的命令分发，且外层 `try/except` 放在 `with` 外面，这样上下文管理器能记录失败状态，顶层仍能输出友好中文提示。
- `README.md` 需要同步说明新增模块和新增日志，避免“陌生人复现测试”文档失真。

## 架构设计
- `main.py`：入口层，负责解析参数、调用业务函数、统一异常处理；接入 `@timer` 与 `FileLogContext`。
- `todo/advanced.py`：高阶语法实践层，提供计时、操作日志上下文、任务迭代、标题归一化。
- `todo/models.py`：数据模型保持不变。
- `todo/storage.py`：JSON 读写保持不变。
- `docs/py_study.md`：沉淀正则 re 知识点。
- `README.md`：同步项目功能、目录结构和日志说明。

数据流：
`argparse` 子命令 → `main()` → `FileLogContext` 记录操作 → 业务函数 → `storage.py` 读写 JSON → `logger` 写 `logs/app.log` → 上下文管理器追加 `logs/operations.log`。

## 目录结构
```text
d:/ai-roadmap/
├── docs/
│   └── py_study.md                 # [MODIFY] 新增正则 re 够用速查，补充 Day1 学习笔记
├── week2-todo/
│   ├── README.md                   # [MODIFY] 增加高阶四件套实践说明、advanced.py 目录项、operations.log 说明
│   ├── main.py                     # [MODIFY] 接入 @timer、FileLogContext、normalize_title、iter_tasks
│   └── todo/
│       └── advanced.py             # [NEW] 实现 timer、FileLogContext、iter_tasks、normalize_title
└── week2/
    └── review.md                   # 不修改，保持 W2 完成记录稳定
```

## 关键代码结构
仅列出需要落地的接口形状，具体实现按现有代码风格完成：

```python
def timer(func: Callable[..., Any]) -> Callable[..., Any]: ...

class FileLogContext:
    def __init__(self, action: str, path: Path = Path("logs/operations.log")) -> None: ...
    def __enter__(self) -> "FileLogContext": ...
    def __exit__(
        self,
        exc_type: Optional[Type[BaseException]],
        exc: Optional[BaseException],
        tb: Optional[TracebackType],
    ) -> bool: ...

def iter_tasks(tasks: Iterable[Task]) -> Iterator[Task]: ...

def normalize_title(title: str) -> str: ...
```

