关于git的使用

# Git 与 GitHub 学习笔记

> 记录 Git 分布式版本控制的核心概念、常用命令，以及 GitHub 上的协作流程。..

## 一、Git 核心概念

### 1. 什么是版本控制
- **版本控制**：记录文件随时间变化的历史，方便回退、对比和协作。
- **本地版本控制** → **集中式版本控制（SVN）** → **分布式版本控制（Git）**。
- Git 是**分布式**的：每个开发者本地都拥有完整的代码仓库和历史记录。

### 2. Git 的三个工作区域
| 区域 | 说明 |
| --- | --- |
| 工作区（Working Directory） | 你电脑上能看到的项目目录 |
| 暂存区（Stage / Index） | 临时存放即将提交的修改 |
| 本地仓库（Repository） | 保存提交历史和版本数据（`.git` 目录） |
| 远程仓库（Remote） | 托管在网络上的仓库，如 GitHub |

### 3. 文件的四种状态
- **Untracked**：新文件，未被 Git 跟踪
- **Modified**：已跟踪文件被修改
- **Staged**：修改已存入暂存区
- **Committed**：修改已提交到本地仓库

### 4. 提交（Commit）
- 提交是对项目某一时刻状态的快照。
- 每次提交都有唯一 ID（SHA-1 哈希），包含作者、时间、提交信息和父提交。
- 多个提交串起来形成一条时间线/分支。

### 5. 分支（Branch）
- 分支本质上是**指向某个提交的可变指针**。
- `HEAD` 是一个指针，指向当前所在的分支（或某个提交）。
- 创建/切换分支成本极低，这是 Git 相比 SVN 的巨大优势。

---

## 二、Git 基础命令速查

### 1. 配置
```bash
# 设置用户名和邮箱（提交身份）
git config --global user.name "你的名字"
git config --global user.email "your@email.com"

# 查看配置
git config --list

# 设置默认编辑器
git config --global core.editor "code --wait"
```

### 2. 创建与克隆仓库
```bash
git init              # 在当前目录初始化一个空仓库
git clone <url>       # 克隆远程仓库到本地
```

### 3. 查看状态与历史
```bash
git status            # 查看工作区/暂存区状态
git log               # 查看提交历史
git log --oneline     # 单行简洁显示
git log --graph       # 图形化显示分支合并历史
git diff              # 查看未暂存的修改
git diff --staged     # 查看已暂存的修改
```

### 4. 添加与提交
```bash
git add <file>        # 将指定文件加入暂存区
git add .             # 添加当前目录所有改动
git commit -m "提交说明"
git commit -am "说明" # 跳过 add，直接提交已跟踪文件的修改
```

### 5. 撤销与回退
```bash
git restore <file>             # 丢弃工作区的修改
git restore --staged <file>    # 将文件从暂存区移出
git reset --soft HEAD~1        # 撤销上一次提交，保留修改在暂存区
git reset --hard HEAD~1        # 彻底回退到上一次提交（危险）
git revert <commit>            # 创建一个新提交来撤销某次提交（安全）
git reflog                     # 查看所有操作记录，找回“丢失”的提交
```

### 6. 远程操作
```bash
git remote -v                  # 查看远程仓库
git remote add origin <url>    # 添加远程仓库
git fetch origin               # 拉取远程更新，不自动合并
git pull origin main           # 拉取并合并（fetch + merge）
git push origin main           # 推送本地分支到远程
git push -u origin main        # 首次推送并建立 upstream 关联
```

---

## 三、分支与合并

```bash
git branch                   # 列出本地分支
git branch dev               # 创建 dev 分支
git checkout dev             # 切换到 dev 分支
git switch dev               # 新写法：切换分支
git checkout -b feature      # 创建并切换到 feature 分支
git switch -c feature        # 新写法
git merge dev                # 将 dev 分支合并到当前分支
git rebase dev               # 将当前分支的提交变基到 dev 之上
git branch -d dev            # 删除已合并的 dev 分支
```

### 合并冲突
- 当两个分支修改了同一文件的同一行时，会产生冲突。
- 冲突文件中会用 `<<<<<<<`、`=======`、`>>>>>>>` 标记不同版本。
- 解决步骤：手动编辑文件 → `git add <file>` → `git commit`。

### merge vs rebase
| 方式 | 特点 |
| --- | --- |
| merge | 保留完整历史，产生一个合并提交，安全但历史较复杂 |
| rebase | 把提交“移植”到目标分支顶部，历史线性整洁，但会改写提交 |

> 原则：**本地未推送的提交可以 rebase，已经共享给别人的提交不要 rebase。**

---

## 四、实用技巧

### 1. `.gitignore`
用于忽略不需要版本控制的文件，例如：
```gitignore
node_modules/
*.log
.DS_Store
.env
dist/
```
- 已跟踪的文件不会被 `.gitignore` 忽略，需先 `git rm --cached <file>`。

### 2. 暂存临时修改（stash）
```bash
git stash           # 把当前未提交的修改储藏起来
git stash list      # 查看储藏列表
git stash pop       # 恢复最近一次储藏并删除记录
git stash apply     # 恢复但不删除储藏
```

### 3. 标签（Tag）
```bash
git tag v1.0.0              # 创建轻量标签
git tag -a v1.0.0 -m "版本说明"  # 创建附注标签
git push origin v1.0.0      # 推送标签到远程
```

### 4. 挑选提交（cherry-pick）
```bash
git cherry-pick <commit>    # 将某个提交应用到当前分支
```

### 5. 提交信息规范
推荐使用约定式提交（Conventional Commits）：
```text
feat: 新增用户登录功能
fix: 修复登录页样式错乱
docs: 更新 README
refactor: 重构工具函数
chore: 更新依赖
```

---

## 五、GitHub 协作流程

### 1. 常用概念
- **Repository（仓库）**：项目目录，包含代码、历史和元数据。
- **README.md**：项目说明文档，仓库首页展示。
- **Fork**：把别人的仓库复制到自己账号下。
- **Pull Request（PR）**：请求将你的分支合并到目标分支，是代码审查的核心。
- **Issue**：用于记录 bug、需求或讨论。
- **Star / Watch / Fork**：收藏、关注、派生项目。

### 2. Fork 协作流程（给开源项目贡献）
1. 在 GitHub 上 Fork 目标仓库到自己的账号。
2. `git clone` 自己 Fork 后的仓库到本地。
3. 创建功能分支：`git switch -c feature/xxx`。
4. 修改、提交、push 到自己的远程。
5. 在 GitHub 上发起 Pull Request。
6. 维护者 Review，讨论修改，最终合并。

### 3. 团队项目协作流程
1. 克隆共享仓库。
2. 从主分支（main/master）创建自己的功能分支。
3. 开发并提交。
4. `git pull --rebase origin main` 保持与主线同步。
5. push 分支并创建 PR。
6. CI 检查 + 代码审查通过后合并。

### 4. GitHub 实用功能
- **GitHub Actions**：自动化 CI/CD、测试、部署。
- **GitHub Pages**：免费托管静态网站/文档。
- **Projects**：看板管理任务。
- **Releases**：发布版本，上传安装包/产物。
- **Discussions**：社区讨论区。
- **Issues 模板 / PR 模板**：规范提交格式。
- **Codespaces**：云端开发环境。

---

## 六、最佳实践与常见坑

1. **频繁提交，每次提交只做一件事**，提交信息清晰。
2. **永远不要在 main/master 上直接开发**，使用功能分支。
3. **先 pull 再 push**，减少冲突。
4. **谨慎使用 `git reset --hard` 和 `git push -f`**，会覆盖历史。
5. **提交前检查 `git status` 和 `git diff`**，避免提交敏感信息。
6. **密码、Token 等敏感信息不要提交**，使用环境变量或 `.env`（并加入 `.gitignore`）。
7. **HTTPS 与 SSH**：HTTPS 每次可能需要输入凭证；SSH 配置密钥后更方便。
8. **保持分支生命周期短**，及时合并并删除已合并分支。

---

## 七、推荐学习资源

- 官方文档：<https://git-scm.com/doc>
- Pro Git 中文版：<https://git-scm.com/book/zh/v2>
- GitHub 官方指南：<https://docs.github.com/>
- 交互式学习：<https://learngitbranching.js.org/>
