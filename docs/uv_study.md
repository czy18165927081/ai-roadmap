# uv 入门知识点总结

> 依据 uv 官方文档（docs.astral.sh/uv）整理，涵盖定位、核心概念、五条使用主线、项目结构、命令速查、国内镜像、常见坑与自测清单。
>
> 一句话定位：**uv 是一个用 Rust 写的 Python 包与项目管理器，一个程序替代 pip、venv、pyenv、pipx、poetry、pip-tools，速度比 pip 快 10–100 倍。**

---

## 目录

1. [uv 要解决什么问题](#1-uv-要解决什么问题)
2. [三个必须先分清的基础概念](#2-三个必须先分清的基础概念)
3. [uv 的能力地图](#3-uv-的能力地图)
4. [安装](#4-安装)
5. [主线一：Python 版本管理](#5-主线一python-版本管理)
6. [主线二：单文件脚本](#6-主线二单文件脚本)
7. [主线三：项目（重点）](#7-主线三项目重点)
8. [主线四：工具与 uvx](#8-主线四工具与-uvx)
9. [主线五：pip 兼容接口](#9-主线五pip-兼容接口)
10. [命令速查表](#10-命令速查表)
11. [国内网络：配置镜像源](#11-国内网络配置镜像源)
12. [六个高频坑](#12-六个高频坑)
13. [自测清单](#13-自测清单)
14. [两小时练习路线](#14-两小时练习路线)

---

## 1. uv 要解决什么问题

Python 的环境管理长期依赖多套工具拼接：`pyenv` 装解释器、`python -m venv` 建环境、`pip install` 装包、`pip freeze > requirements.txt` 记录版本。任何一步漏掉，环境就会不可复现。

传统方案的三个具体痛点：

- **工具割裂**：装包、建环境、切版本分属四个不同命令，心智负担高。
- **速度慢**：pip 解析和安装依赖经常是分钟级。
- **锁文件不跨平台**：`requirements.txt` 只锁当前平台，Mac 上锁定的依赖在 Windows 上可能装不上。

uv 的解法是**用一套统一模型覆盖解释器、依赖、环境三件事**，并用 Rust 实现解析器获得数量级的速度提升。

---

## 2. 三个必须先分清的基础概念

### 2.1 Python 解释器

即 `python` 程序本身，版本形如 3.10 / 3.11 / 3.12。它决定了语法特性和 C 扩展 ABI 兼容性。

### 2.2 第三方包（依赖）

从 PyPI 下载的代码库，如 `requests`、`numpy`。每个包自身又有依赖，形成一棵**依赖树**。

### 2.3 虚拟环境

一个文件夹，内含「一个特定解释器 + 一套独立安装的包」。

**为什么必须要有：**

- 项目 A 需要 `django==4.2`，项目 B 需要 `django==5.0`。
- 若都装在系统 Python 里，装 A 就会破坏 B。
- 虚拟环境给每个项目一个隔离沙盒，各装各的，互不干扰。

> 记忆锚点：**解释器 = 语言本身；包 = 别人写的代码；虚拟环境 = 隔离的沙盒。**

---

## 3. uv 的能力地图

uv 的功能分为若干**可独立使用、也可组合**的模块：

| 模块 | 解决的问题 | 代表命令 |
| --- | --- | --- |
| Python 版本管理 | 装/切/固定解释器 | `uv python install` / `pin` |
| 脚本（Scripts） | 单个 .py 文件的依赖 | `uv run` / `uv add --script` |
| 项目（Projects） | 有 pyproject.toml 的工程 | `uv init` / `add` / `sync` |
| 工具（Tools） | 命令行工具的分发运行 | `uvx` / `uv tool install` |
| pip 兼容接口 | 老工作流平移 | `uv pip install` |
| 工具类（Utility） | 缓存与自身维护 | `uv cache clean` / `uv self update` |

可以只用其中一块，例如只把 `uv pip` 当 pip 的加速版，其余不碰，完全合法。

---

## 4. 安装

**macOS / Linux**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows（PowerShell）**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

其他方式：`pip install uv`、`brew install uv`、`winget install astral-sh.uv` 等。

**验证**

```bash
uv
```

能看到帮助菜单即安装成功。

**关键特点：uv 是单个静态二进制文件，不需要预先安装 Python，也不需要 Rust 环境。**

---

## 5. 主线一：Python 版本管理

```bash
uv python install 3.10 3.11 3.12   # 一次装多个版本
uv python list                      # 列出本机可用版本
uv python find                      # 查看当前会使用的解释器
uv python pin 3.11                  # 固定当前目录使用 3.11
uv python uninstall 3.10            # 卸载
```

`uv python pin 3.11` 会在当前目录写入 `.python-version` 文件，此后该目录下所有 uv 命令自动使用 3.11。

**进阶用法**：不必预先安装 Python，直接按需下载：

```bash
uv venv --python 3.12.0        # 若本机没有 3.12.0，uv 会自动下载
uv run --python pypy@3.8 -- python
```

---

## 6. 主线二：单文件脚本

写作业、刷题、临时工具通常只有一个 `main.py`，为它建完整项目太重。uv 支持**把依赖声明写进脚本文件头部的注释**（PEP 723 内联元数据）。

```bash
echo 'import requests; print(requests.get("https://astral.sh"))' > example.py

uv add --script example.py requests   # 自动写入内联元数据

uv run example.py                     # 临时建隔离环境并运行
```

插入后的文件头部形如：

```python
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "requests",
# ]
# ///

import requests
print(requests.get("https://astral.sh"))
```

**特性：**

- 环境是**临时的**，跑完不污染系统。
- 文件自包含，发给别人后对方 `uv run example.py` 即可运行，无需安装说明。
- 移除依赖：`uv remove --script example.py requests`

---

## 7. 主线三：项目（重点）

### 7.1 项目目录结构

```
my-project/
├── pyproject.toml     # 需求说明书：宽泛依赖声明
├── uv.lock            # 精确采购清单：跨平台锁定版本（提交 git）
├── .python-version    # 固定解释器版本
├── .venv/             # 实际虚拟环境（不提交 git）
├── README.md
└── main.py
```

### 7.2 四个文件的分工

| 文件 | 作用 | 是否提交 git |
| --- | --- | --- |
| `pyproject.toml` | 声明项目元数据与**宽泛**依赖要求（如 `requests >= 2.31`）。uv 靠它识别项目根目录 | 是 |
| `uv.lock` | 记录**跨平台、跨 Python 版本**的精确解析结果（universal lockfile） | **是** |
| `.venv/` | 真实虚拟环境，供解释器与编辑器使用 | 否（uv 自动生成 `.gitignore` 排除） |
| `.python-version` | 固定解释器版本 | 建议是 |

**核心记忆法**：

> **`pyproject.toml` 是菜谱，`uv.lock` 是精确到克的采购单，`.venv` 是那口专用的锅。**

**`uv.lock` 相比 `requirements.txt` 的关键优势**：它是一份包含所有平台（操作系统、架构、Python 版本）分支的清单。`requirements.txt` 只能锁住生成时的平台，跨平台部署容易失败；`uv.lock` 天然跨平台。

> 补充：PEP 751 标准化的 `pylock.toml` 是工具无关的解析格式。uv 支持导出（`uv export -o pylock.toml`）与在 `uv pip` 中使用，但项目接口内部仍使用 `uv.lock`，因为部分功能无法用 `pylock.toml` 表达。

### 7.3 完整工作流

```bash
uv init my-project      # 1. 创建项目骨架
cd my-project

uv add requests         # 2. 添加依赖
uv run main.py          # 3. 在项目环境中运行
```

**`uv add requests` 一条命令实际完成四件事：**

1. 写入 `pyproject.toml`
2. 创建 `.venv`
3. 解析依赖树并写 `uv.lock`
4. 安装包到环境

**其他常用命令：**

```bash
uv remove requests      # 移除依赖，同步更新 lock 与环境
uv sync                 # 按 uv.lock 对齐环境（拉代码后第一条命令）
uv lock                 # 只重算 lockfile，不改动环境
uv tree                 # 查看依赖树，排查"谁引入了这个包"
uv build                # 构建分发包
uv publish              # 发布到包索引
```

### 7.4 两条铁律

**铁律一：项目里不要用 `uv pip install`。**

`uv pip install` 只往 `.venv` 里塞包，不写 `pyproject.toml`、不改 `uv.lock`。下次 `uv sync` 会把它当多余内容清掉，导致"我明明装了为什么又没了"。

- 加项目依赖 → `uv add`
- 临时试一下 → `uvx` 或 `uv run --with`

**铁律二：临时依赖用 `--with`，不要污染项目依赖。**

```bash
uv run --with rich main.py          # 本次运行临时带上 rich
uv run --isolated main.py           # 在完全隔离的临时环境中运行
```

### 7.5 `uv sync` 与 `uv lock` 的区别

| 命令 | 更新 uv.lock | 改动 .venv |
| --- | --- | --- |
| `uv lock` | ✅ | ❌ |
| `uv sync` | ✅（必要时） | ✅ |

`uv sync` 是协作场景的核心：同事拉下仓库后一条命令还原一模一样的环境。

### 7.6 关闭自动管理

若不想让 uv 托管环境（例如已有自己的流程）：

```toml
[tool.uv]
managed = false
```

---

## 8. 主线四：工具与 uvx

有些包是**命令行程序**而非库：`ruff`（代码检查）、`black`（格式化）、`httpie`（接口调试）。全局 `pip install` 会导致工具间依赖冲突，pipx 就是为此而生，uv 的对应物是 `uvx`。

```bash
uvx pycowsay 'hello world!'   # uv tool run 的别名：临时下载、运行、不留痕
uv tool install ruff           # 安装为常驻命令
uv tool list                   # 列出已装工具
uv tool uninstall ruff
uv tool update-shell           # 把工具目录加入 PATH
```

**一句话区分：**

- `uvx` = 用完即焚，适合试用一次性工具
- `uv tool install` = 常驻可用，适合日常固定工具

---

## 9. 主线五：pip 兼容接口

用于存量项目与老 CI 脚本迁移，无需重构，直接获得提速。

**环境管理（替代 venv / virtualenv）**

```bash
uv venv
```

**包管理（替代 pip / pipdeptree）**

```bash
uv pip install requests
uv pip list
uv pip freeze
uv pip show requests
uv pip check
uv pip uninstall requests
uv pip tree
```

**锁定（替代 pip-tools）**

```bash
uv pip compile requirements.in --universal -o requirements.txt
uv pip sync requirements.txt
```

`--universal` 让编译结果跨平台，这是 pip-tools 做不到的。

> ⚠️ 官方明确提醒：这些命令**并不完全等价**于它们模仿的工具，越偏离常见用法越容易遇到行为差异。适合平移，不适合指望 100% 一致。

---

## 10. 命令速查表

| 需求 | 命令 |
| --- | --- |
| 安装 Python 版本 | `uv python install 3.12` |
| 列出可用版本 | `uv python list` |
| 固定当前目录版本 | `uv python pin 3.12` |
| 新建项目 | `uv init 项目名` |
| 添加依赖 | `uv add X` |
| 移除依赖 | `uv remove X` |
| 按锁文件还原环境 | `uv sync` |
| 重算锁文件 | `uv lock` |
| 在项目环境运行 | `uv run main.py` |
| 临时带包运行 | `uv run --with X main.py` |
| 查看依赖树 | `uv tree` |
| 临时运行工具 | `uvx 工具名` |
| 常驻安装工具 | `uv tool install 工具名` |
| 创建虚拟环境 | `uv venv` |
| 当作 pip 使用 | `uv pip install X` |
| 脚本加依赖 | `uv add --script a.py X` |
| 构建 / 发布 | `uv build` / `uv publish` |
| 查看缓存目录 | `uv cache dir` |
| 清理缓存 | `uv cache clean` / `uv cache prune` |
| 升级 uv 自身 | `uv self update` |

---

## 11. 国内网络：配置镜像源

默认索引是 `https://pypi.org/simple`，国内访问可能较慢。

**方式一：写进 `pyproject.toml`（推荐，随项目走）**

```toml
[[tool.uv.index]]
name = "tuna"
url = "https://pypi.tuna.tsinghua.edu.cn/simple"
default = true
```

**方式二：全局配置文件 `uv.toml`**

```toml
[[index]]
name = "tuna"
url = "https://pypi.tuna.tsinghua.edu.cn/simple"
default = true
```

**`default = true` 的真实语义（容易理解错）：**

- 会**关闭 PyPI 官方默认索引**
- 同时把这个源的优先级排到**最低**

只有一个源时，实际效果就是"只用它"。

> 注意：旧的 `index-url` 配置项已被标记 deprecated，官方推荐使用 `index`。网上很多教程仍在教 `UV_INDEX_URL`，能用但不是最新写法。

**专用索引场景**：某些包只在特定源（如 PyTorch）提供，可用 `explicit = true` 限定只对指定包生效：

```toml
[[tool.uv.index]]
name = "pytorch"
url = "https://download.pytorch.org/whl/cu130"
explicit = true

[tool.uv.sources]
torch = { index = "pytorch" }
```

---

## 12. 六个高频坑

1. **在项目里用 `uv pip install`**
   下次 `uv sync` 会被清掉。正确做法是 `uv add`。

2. **把 `.venv` 提交到 git**
   仓库体积爆炸。uv 会自动生成 `.gitignore` 排除它，手动建的环境不会。

3. **把 `uv.lock` 排除在 git 之外**
   协作时环境无法复现。这个文件必须提交。

4. **手动编辑 `uv.lock`**
   它是可读的 TOML，但由 uv 托管，手改会导致校验失败。

5. **混淆 `uv sync` 与 `uv lock`**
   `uv lock` 只算不动环境；`uv sync` 会让环境对齐锁文件。

6. **在已有 `pyproject.toml` 的目录里跑 `uv init`**
   会报错或产生结构混乱。先看清目录状态。

---

## 13. 自测清单

能答上以下 8 题，说明已经入门：

- [ ] `pyproject.toml` 与 `uv.lock` 各解决什么问题？为什么 lock 要提交而 `.venv` 不能？
- [ ] 同事拉下你的仓库，第一条命令该敲什么？为什么不是 `pip install -r`？
- [ ] `uvx` 与 `uv tool install` 的区别是什么？各举一个使用场景。
- [ ] 为什么 `uv pip install` 装好的包，`uv sync` 之后会消失？
- [ ] `uv run --with requests main.py` 与 `uv add requests` 的差别在哪？
- [ ] 虚拟环境到底隔离了什么？不隔离会出什么具体问题？
- [ ] `uv pip compile --universal` 中的 `universal` 解决了 pip-tools 的什么缺陷？
- [ ] `uv python pin` 写出的文件叫什么？谁在读它？

---

## 14. 两小时练习路线

按顺序做一遍，可形成肌肉记忆：

1. `uv python install 3.12` → `uv python list`，确认装上了。
2. 新建目录，写一个裸 `example.py`，用 `uv add --script` 加 `requests`，`uv run` 跑通。
3. `uv init demo` → `cd demo` → `uv add requests`，对比 `pyproject.toml` 与 `uv.lock` 的内容差异。
4. 删掉 `.venv`，执行 `uv sync`，观察它如何重建环境。
5. `uv tree` 查看依赖树。
6. `uvx ruff --version` 体验即时运行。
7. 故意在项目里执行 `uv pip install rich`，再 `uv sync`，亲眼看到它被清掉。

> 第 7 步不要跳过，它比读十遍文档更能建立正确直觉。

---

## 附：关键要点浓缩

- uv = 解释器管理 + 依赖管理 + 环境管理 + 工具运行，四合一。
- 项目三件套：`pyproject.toml`（宽泛要求）、`uv.lock`（精确锁定，跨平台）、`.venv`（实际环境）。
- 加依赖永远用 `uv add`，不要用 `uv pip install`。
- 换机器 / 拉代码第一条命令是 `uv sync`。
- 临时试工具用 `uvx`，固定用 `uv tool install`。
- `uv.lock` 必须进 git，`.venv` 必须不进 git。

---

*整理依据：uv 官方文档 <https://docs.astral.sh/uv/>（首页、Features、Project structure and files、Settings 各页）。*
