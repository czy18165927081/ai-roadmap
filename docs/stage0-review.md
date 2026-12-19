# 阶段 0 复盘：工程地基（Git + Python 工程化 + Linux + Shell）

> 日期：2026-12-19（计划日 2027-01-03，元旦假期提前收官）
> 覆盖：W1–W4（2026-12-08 ~ 2027-01-03）｜ 参考：尚硅谷《3天搞定Linux，1天搞定Shell》<https://www.bilibili.com/video/BV1WY4y1H7d3/>
> 本文件由 AI 按用户「你帮我做」授权起草；「还不会的 5 个点」与「阶段 1 准备 3 件事」建议由蔡宗耀本人按真实情况核对改写。

## 一、四个模块各掌握了什么

### 1. Git（W1）
- 本地三区（工作区 / 暂存区 / 版本库）与 `add`→`commit`→`push` 流程。
- 分支、合并、冲突处理；`git log` / `git diff` / `git status` 排查；`.gitignore` 排除临时文件。
- 标签管理：`git tag` 给里程碑封存坐标（本阶段末打 `stage0` 标签）。
- 产出：`docs/git_study.md`、`docs/GitHub_study.md`。

### 2. Python 工程化（W2）
- 虚拟环境隔离依赖（venv / uv），`requirements.txt` 锁定版本；模块化与包结构。
- 异常处理、日志、文件读写、类型注解、装饰器/生成器等进阶语法。
- 产出：`docs/py_study.md`、`docs/uv_study.md`、`docs/markdown_study.md`。

### 3. Linux（W3）
- 装 Ubuntu 24.04.5 虚拟机 + VirtualBox 增强功能 + 共享文件夹 + SSH 免密。
- 文件系统目录树、绝对路径/相对路径；vim 三种模式；文件/目录/查找/管道/重定向/权限/用户/压缩七类命令。
- 产出：`week3/`（7 天笔记 + backup.sh + README + review）、`docs/linux-cheatsheet.md`（前七类 75 条）。

### 4. Shell（W4）
- 变量（`$0`/`$1`/`$#`/`$@`/`$*`/`$?`）、条件判断（`[ ]`/`[[ ]]`）、流程控制（if/case/for/while）、函数与 `source`。
- 进程/端口排查（`ps`/`ss`）、定时任务（crontab）、包管理（apt/dpkg ↔ rpm/yum）、tar 归档、环境初始化脚本。
- 产出：`week4/scripts/` 8 个脚本 + `tools/setup-env.sh` + `week4/setup-output.txt` + 四天笔记 + 本周 README。

## 二、还不熟练的 5 个点（建议本人核对/改写）

> 以下前 4 项来自前几日验收记录中「属本人掌握、仍待本人确认」的点，第 5 项来自复盘草稿；是否真的不会，请以本人自评为准。

1. **`"$*"` 与 `"$@"` 的引号边界**：单独 `$*` 与 `$@` 看似相同，但加双引号后 `"$@"` 保留每个参数为独立字段，`"$*"` 合并为一个以 IFS 分隔的字符串。`args.sh` 已真机对比，仍需本人合上笔记口述。
2. **`$?` 退出码的用途**：表示上一条命令的退出状态（0 成功，非 0 失败）；`check_file.sh` 无参数分支用 `exit 1` 表示失败。仍需本人复述。
3. **`[ ]` 与 `[[ ]]` 的区别**：`[[ ]]` 是关键字支持 `=~` 正则、无单词拆分、空值安全；`[ ]` 是外部命令兼容性好。`grade.sh` 用了 `[[ =~ ]]`。仍需本人说出一条区别。
4. **函数 / `source` / `tar -C`**：`lib.sh` 用函数封装日志、`archive.sh` 用 `source "$SCRIPT_DIR/lib.sh"` 复用、`tar -C "$parent" "$name"` 避免绝对路径入包。仍需本人解释三者作用。
5. **awk / sed 文本处理**：W3–W4 只作选学（P83–P88），尚未系统练习；阶段 1 后会频繁用到，需补。

## 三、阶段 1（MySQL）要提前准备的 3 件事

1. **明确数据库三概念**：数据库（DB）/ 数据库管理系统（DBMS）/ SQL 的区别；理解「为什么不用文件存数据」——并发、事务、查询效率。
2. **备好本机 MySQL 8.0 环境**：W5 在 Windows 本机安装（服务名 MySQL80，端口 3306），记牢 root 密码存放位置（**不写进仓库**），确认 `mysql -uroot -p` 能进、`select version();` 能返回版本号。
3. **预建练习素材方案**：W5 要用 `myemployees.sql`（课程提供则导入，找不到就自建四张表 + 20 条数据）。提前想好按 W7 建模能力自建的路子，避免卡在找素材上。

## 四、阶段 0 能力自检清单

- [x] 能用 Git 完整走一遍 add / commit / tag 流程
- [x] 能用 uv 建虚拟环境并锁定依赖
- [x] 能在 Ubuntu 虚拟机里独立敲七类 Linux 命令
- [x] 能写出带参数校验、条件、循环的 Shell 脚本
- [x] 能写自定义函数并用 `source` 复用
- [x] 能写一键环境初始化脚本并真机跑通
- [ ] 能合上笔记口述 5 个不熟练点（待本人确认）
- [ ] 能在 5 分钟内演示「从零搭 Linux 开发环境 + 跑起一个 Python 项目」（待本人演示）
- [ ] 能说出 `yum` 与 `apt` 的对应关系（README 第四节已列，待本人复述）

## 五、阶段 0 产出索引

- Git：`docs/git_study.md`、`docs/GitHub_study.md`
- Python：`docs/py_study.md`、`docs/uv_study.md`、`docs/markdown_study.md`
- Linux：`week3/README.md`、`week3/review.md`、`docs/linux-cheatsheet.md`
- Shell：`week4/README.md`、`week4/scripts/`（8 个脚本）、`tools/setup-env.sh`、`week4/setup-output.txt`
