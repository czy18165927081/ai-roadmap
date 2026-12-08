# Git 与 GitHub 基础知识点   

## 一、Git 是什么

Git 是一个**分布式版本控制系统**，用来记录代码的每一次修改历史，支持多人协作、随时回退到任意历史版本。每个开发者本地都有一个完整的仓库（含全部历史），不依赖服务器也能提交、查看历史。

### 1. 三个工作区域

| 区域 | 说明 |
| --- | --- |
| 工作区（Working Directory） | 你实际看到、编辑的文件 |
| 暂存区（Staging Area / Index） | `git add` 后暂存改动的地方，是提交前的"预备区" |
| 本地仓库（Repository） | `git commit` 后把改动永久记录进 `.git` 目录 |

再往外一层是**远程仓库**（GitHub 等服务器上的仓库），通过 push / pull / fetch 与之同步。

### 2. 文件的四种状态

- **未跟踪（untracked）**：新建文件，Git 还没管；
- **已修改（modified）**：跟踪过，但工作区内容与上次提交不同；
- **已暂存（staged）**：改动已 `git add`，等待提交；
- **已提交（committed）**：已安全存入本地仓库。

### 3. 首次使用前配置

```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
git config --global --list      # 查看全局配置
```

### 4. 基本提交三步

```bash
git init                    # 在目录中初始化仓库
git status                  # 查看当前状态
git add 文件名 / git add .   # 加入暂存区
git commit -m "说明"        # 提交到本地仓库
git log --oneline           # 查看提交历史
```

`git commit` 每次生成一个**提交对象**，带有唯一哈希值、作者、时间、说明和父提交指针。

## 二、分支

### 1. 分支的本质

Git 的分支本质就是**一个可移动的指针（引用）**，指向某个 commit 对象；另有一个特殊指针 `HEAD`，代表"当前所在分支"。

- 新建分支只是新建一个指针，**不复制文件**，非常轻量；
- 提交时当前分支指针自动向前移动，`HEAD` 跟随。

### 2. 分支基本操作

```bash
git branch                 # 列出本地分支，* 标记当前分支
git branch dev             # 创建 dev 分支（不切换）
git branch -d dev          # 删除已合并的分支；-D 强制删除
git checkout dev           # 旧命令：切换分支
git checkout -b dev        # 旧命令：创建并切换
git switch dev             # 新命令：切换分支（语义更清晰）
git switch -c dev          # 新命令：创建并切换
```

`git checkout` 一词多用（既能切分支又能撤销文件），容易混淆，新版本推荐用 `git switch` 切分支、`git restore` 恢复文件。

## 三、合并分支（git merge）

用法：**站在目标分支上，把另一个分支合并进来**。

```bash
git switch main        # 切到接收合并的分支
git merge dev          # 把 dev 合并到 main
```

两种情况：

1. **快进合并（fast-forward）**：main 没有新提交，dev 只是在 main 基础上往前进 → 直接把 main 指针挪到 dev，**不产生新的提交**；
2. **三路合并（3-way merge）**：两边都有各自的新提交、历史分叉 → Git 自动生成一个**合并提交**。

### 合并提交（merge commit）的含义

- 它是一个**有两个父提交**的特殊提交，分别指向两条分支的末端；
- 作用：记录"两条分支在此汇合"，同时保留两条历史线；
- 快进合并不会产生合并提交；也可用 `git merge --no-ff` 强制产生合并提交，保留分支痕迹。

## 四、冲突

### 1. 冲突产生的原因

两个分支**修改了同一个文件的同一处位置**，Git 无法自动判断该保留哪一份，于是标记为冲突，交给人决定。
改不同文件、或同一文件的不同行，通常能自动合并，不会冲突。

### 2. 冲突标记的含义

```
<<<<<<< HEAD
当前分支（HEAD 指向，也就是你所在分支）的内容
=======
被合并进来的那个分支的内容
>>>>>>> dev
```

`<<<<<<<` 与 `=======` 之间是本地版本，`=======` 与 `>>>>>>>` 之间是对方版本。

### 3. 手工解决流程

1. 打开冲突文件，删除 `<<<<<<<`、`=======`、`>>>>>>>` 三行标记；
2. 编辑成最终想要的内容（可保留一方，也可两边整合）；
3. 保存文件；
4. `git add 文件名` 标记冲突已解决；
5. `git commit` 完成本次合并提交。

想放弃这次合并、回到合并前状态：`git merge --abort`。

## 五、远程仓库与 GitHub

### 1. GitHub 账号与远程仓库

- **GitHub 账号**：平台身份，用于管理自己的远程仓库、权限与协作成员；
- **远程仓库**：托管在服务器上的仓库，用于共享代码、多人协作，与本地仓库相互独立、通过推送/拉取同步。

### 2. git remote add origin `<url>` —— 远程地址别名

```bash
git remote add origin https://github.com/用户名/仓库名.git
git remote -v        # 查看已配置的远程地址
```

- `origin` 是约定俗成的**远程别名**（不是关键字，可自定义），之后 push / pull 直接写 `origin` 即可，不用敲长地址；
- 想在本地已有仓库关联远程时用它；`git clone` 下来的仓库已自动配好 origin，无需再 add。

### 3. git push -u origin master —— 首次推送与上游跟踪

```bash
git push -u origin master
```

- `push`：把本地分支的提交上传到远程仓库；
- `-u`（即 `--set-upstream`）：**建立上游跟踪关系**，把本地 `master` 与远程 `origin/master` 绑定；
- 首次推送加 `-u` 后，以后直接 `git push` / `git pull` 即可，不必再写远程名和分支名。
- 查看跟踪关系：`git branch -vv`。

> 若远程默认分支叫 `main`（GitHub 现在的默认），把上面的 `master` 换成 `main`。

### 4. git clone —— 克隆

```bash
git clone 仓库地址
git clone 仓库地址 自定义目录名
```

- 一次性把远程仓库**完整复制到本地**，包含全部提交历史、分支、远程配置；
- 自动创建本地默认分支、自动配好 `origin`，不需要再 `remote add`；
- 适合接手一个已有项目开始开发。

### 5. git pull 与 git fetch 的区别

| 命令 | 行为 | 是否改动本地代码 |
| --- | --- | --- |
| `git fetch origin` | 只把远程最新提交下载到本地远程追踪分支（`origin/xxx`） | **不改**，安全，可先查看再决定 |
| `git pull origin main` | 相当于 `git fetch` + `git merge origin/main`，下载后立刻合并 | **会改**，有冲突则进入冲突状态 |

简单记：**fetch 只"下载远程信息"，pull 是"下载 + 合并"**。
`git pull --rebase` 则是 fetch + rebase，把本地提交接到远程最新提交之后，历史更干净。

## 六、团队协作中的冲突

### 产生过程

多人向同一个分支（如 main）提交，**不同人在同一文件同一位置修改，先后推送**：

1. A 先 push 成功；
2. B 本地版本落后，也改了同一处，push 被远程拒绝（non-fast-forward）；
3. B 必须先 `git pull` 拉取远程最新代码，此时产生合并冲突；
4. 手工解决冲突（删标记 → 编辑 → `git add` → `git commit`）；
5. 再次 `git push` 成功。

### 预防习惯

- 开工前先 `git pull`，保持本地最新；
- 小颗粒提交、小分支开发，尽量避免多人长期改同一文件；
- 合并到主干走 PR / MR 评审，减少直接 push 主分支；
- 明确分工，减少同一文件同一区域并行修改。

## 七、Fork 与 Pull Request

### 1. PR（Pull Request）是什么

PR 全称 **Pull Request**（拉取请求），GitLab 中叫 MR（Merge Request）。

一句话：**向仓库维护者发起请求，请他把你的分支代码合并进目标仓库。**

它不只是合并代码，还是**代码评审、讨论、流程管控**的载体：维护者可在线查看 diff、评论、要求修改，通过后才会合并。

### 2. 为什么要先 Fork 而不是直接 push 原仓库

核心是**权限与风险控制**：

- 外部贡献者通常**没有原仓库的写权限**，无法直接 push；
- `fork` 把原仓库复制一份到自己账号下，自己拥有写权限，可以自由提交；
- 改完后再发 PR 请求原仓库维护者审核合并；
- 这样外部改动**不会直接污染原仓库**，维护者拥有最终决定权。

一句话：**没有写权限 → fork 一份自己改，再提 PR 给原仓库。**

> 同仓库内部成员有写权限时，可直接建功能分支在本仓库提 PR，不必 fork。

### 3. Fork + PR 完整协作流程

1. 在原仓库页面点 **Fork**，复制到自己账号；
2. `git clone` 克隆**自己 Fork 后的副本**到本地；
3. 新建功能分支（`git switch -c feature-xxx`），在分支上开发、提交；
4. `git push` 推送到自己的远程 Fork 仓库；
5. 在 GitHub 页面从自己的分支发起 PR，目标选原仓库的目标分支；
6. 维护者 **Review**：提意见 → 你继续在分支上修改并 push，PR 自动更新；
7. 评审通过后维护者合并；之后可删除临时分支，并把原仓库的更新同步到自己的 Fork（添加 upstream 远程后 fetch / merge）。

```bash
git remote add upstream https://github.com/原作者/原仓库.git
git fetch upstream
git switch main && git merge upstream/main
```

## 八、Gitflow 工作流

核心思想：**按发布周期拆分长期分支 + 临时分支，隔离"开发 / 集成 / 测试 / 上线 / 紧急修复"**。

| 分支 | 角色 |
| --- | --- |
| `master` / `main` | 生产稳定分支，随时可上线，打版本 tag，**不直接提交代码** |
| `develop` | 集成分支，已完成的功能都合到这里，作为下一版本的开发基线 |
| `feature/*` | 从 develop 分出，开发单个新功能，完成后合回 develop |
| `release/*` | 从 develop 拉出，发布前只做测试、文档、小 bug 修复，稳定后合入 master 和 develop |
| `hotfix/*` | 从 master 拉出，修线上紧急 bug，修完**同时合回 master 与 develop**，保证两边一致 |

记忆要点：**master 保存可发布的稳定版，feature 承载单个功能的开发，一切改动最终都汇回主干。**

## 九、SSH 密钥与免密登录

目的：用非对称密钥完成身份认证，push / pull / clone 时不再输入账号密码。

```bash
ssh-keygen -t ed25519 -C "你的邮箱"     # 生成密钥对，一路回车用默认
# 旧环境也可用: ssh-keygen -t rsa -b 4096
```

- 生成两个文件：私钥 `id_ed25519`（**本地保密，绝不外传**）、公钥 `id_ed25519.pub`（可公开）；
- 复制公钥内容，GitHub → Settings → SSH and GPG keys → New SSH key，粘贴保存；
- 仓库地址使用 SSH 形式：`git@github.com:用户名/仓库名.git`，之后免密操作；
- 测试连通性：`ssh -T git@github.com`。

## 十、.gitignore

用来告诉 Git **哪些文件不需要纳入版本管理**（如依赖目录、日志、密钥、构建产物）。

常见写法：

```gitignore
# 注释
*.log              # 忽略所有 .log 文件
/dist              # 忽略仓库根目录下的 dist 文件夹
**/node_modules    # 忽略任意层级下的 node_modules
.env               # 忽略环境变量文件
!important.txt     # 取反：不忽略 important.txt（优先级高于前面的规则）
```

生效方式与注意点：

- **只对未被 Git 跟踪的文件生效**；已被 `git add` 跟踪过的文件，改 .gitignore 也不会自动忽略，需先 `git rm --cached 文件名`；
- 可在子目录写独立的 .gitignore，就近规则优先、上层规则叠加；
- 全局忽略可用 `~/.gitignore_global` 配合 `git config --global core.excludesfile`；
- 已提交过的 .gitignore 修改后需要 commit 才会随仓库共享。




## 附：常用命令速查

```bash
# 初始化与配置
git init
git config --global user.name "名字"
git config --global user.email "邮箱"

# 提交
git status
git add .
git commit -m "说明"
git log --oneline --graph

# 分支
git branch
git branch dev
git switch -c dev
git switch main
git merge dev
git branch -d dev

# 远程
git remote add origin <url>
git remote -v
git push -u origin main
git push
git clone <url>
git pull
git fetch
git remote add upstream <原仓库url>

# 撤销与回退
git restore 文件名          # 撤销工作区修改
git restore --staged 文件名 # 取消暂存
git reset --soft HEAD~1     # 撤销最近一次提交，保留改动
git merge --abort           # 放弃本次合并
```
